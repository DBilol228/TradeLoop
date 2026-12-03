from datetime import datetime, timezone
from typing import Literal
from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy import or_, select
from sqlalchemy.orm import Session
from app.core.security import get_current_user, require_admin
from app.database.database import get_db
from app.models.dispute import Dispute
from app.models.trade import Trade
from app.models.user import User
from app.schemas.dispute import DisputeCreate, DisputeDecision, DisputeResponse
from app.services.notifications import create_notification
from app.services.trading import lock_trade_listings

router = APIRouter(tags=["Trade disputes"])


def own_trade(db, trade_id, user, lock=False):
    query = select(Trade).where(Trade.id == trade_id, or_(Trade.sender_id == user.id, Trade.receiver_id == user.id))
    if lock:
        query = query.with_for_update().execution_options(populate_existing=True)
    trade = db.scalar(query)
    if trade is None:
        raise HTTPException(404, detail="Trade not found")
    return trade


def notify_participants(db, trade, event):
    for user_id in (trade.sender_id, trade.receiver_id):
        create_notification(db, user_id, event, event, trade.id)


@router.post("/trades/{trade_id}/dispute", response_model=DisputeResponse, status_code=201)
def open_dispute(trade_id: int, data: DisputeCreate, db: Session = Depends(get_db), user: User = Depends(get_current_user)):
    trade = own_trade(db, trade_id, user, lock=True)
    if trade.status not in ("accepted", "completed"):
        raise HTTPException(409, detail="Disputes require an accepted or completed exchange")
    if db.scalar(select(Dispute.id).where(Dispute.trade_id == trade.id)) is not None:
        raise HTTPException(409, detail="Dispute already exists")
    dispute = Dispute(trade_id=trade.id, opened_by=user.id, reason=data.reason)
    db.add(dispute)
    notify_participants(db, trade, "dispute_opened")
    db.commit()
    db.refresh(dispute)
    return dispute


@router.get("/trades/{trade_id}/dispute", response_model=DisputeResponse | None)
def get_dispute(trade_id: int, db: Session = Depends(get_db), user: User = Depends(get_current_user)):
    own_trade(db, trade_id, user)
    return db.scalar(select(Dispute).where(Dispute.trade_id == trade_id))


@router.get("/admin/disputes", response_model=list[DisputeResponse])
def admin_disputes(status: Literal["open", "resolved", "dismissed", "cancelled"] | None = None,
                   limit: int = Query(20, ge=1, le=100), offset: int = Query(0, ge=0),
                   db: Session = Depends(get_db), admin: User = Depends(require_admin)):
    query = select(Dispute)
    if status:
        query = query.where(Dispute.status == status)
    return db.scalars(query.order_by(Dispute.id.desc()).offset(offset).limit(limit)).all()


@router.patch("/admin/disputes/{dispute_id}", response_model=DisputeResponse)
def decide_dispute(dispute_id: int, data: DisputeDecision, db: Session = Depends(get_db), admin: User = Depends(require_admin)):
    # Always lock trade before dispute/listings, matching open/confirm lock order.
    trade_id = db.scalar(select(Dispute.trade_id).where(Dispute.id == dispute_id))
    if trade_id is None:
        raise HTTPException(404, detail="Dispute not found")
    trade = db.scalar(select(Trade).where(Trade.id == trade_id).with_for_update().execution_options(populate_existing=True))
    dispute = db.scalar(select(Dispute).where(Dispute.id == dispute_id).with_for_update().execution_options(populate_existing=True))
    if admin.id in (trade.sender_id, trade.receiver_id):
        raise HTTPException(403, detail="An administrator cannot decide their own exchange dispute")
    if dispute.status != "open":
        raise HTTPException(409, detail="Dispute already reviewed")
    if data.status == "cancelled":
        if trade.status != "accepted":
            raise HTTPException(409, detail="A completed exchange cannot be reversed")
        items = lock_trade_listings(db, trade)
        if any(item.status != "reserved" for item in items):
            raise HTTPException(409, detail="Trade listings must be reserved")
        trade.status = "cancelled"
        for item in items:
            item.status = "paused"
            item.is_admin_paused = True
    dispute.status = data.status
    dispute.response = data.response
    dispute.reviewed_by = admin.id
    dispute.reviewed_at = datetime.now(timezone.utc)
    notify_participants(db, trade, "dispute_reviewed")
    db.commit()
    db.refresh(dispute)
    return dispute
