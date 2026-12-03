from typing import Literal
from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy import or_, select
from sqlalchemy.orm import Session
from app.core.security import get_current_user, get_optional_user
from app.database.database import get_db
from app.models.trade import Trade
from app.models.user import User
from app.schemas.trade import TradeCreate, TradeResponse, TradeStatus
from app.services.trading import *
from app.schemas.trade import FairTradeResponse

router = APIRouter(prefix="/trades", tags=["Trades"])

@router.post("", response_model=TradeResponse, status_code=201)
def send_trade_offer(
    data: TradeCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    try:
        trade = create_trade(db, data, current_user)
        db.commit()
    except Exception:
        db.rollback()
        raise
    db.refresh(trade)
    return trade

@router.get("", response_model=list[TradeResponse])
def get_trades(
    direction: Literal["incoming", "outgoing"] | None = None,
    status: TradeStatus | None = None,
    limit: int = Query(default=20, ge=1, le=100),
    offset: int = Query(default=0, ge=0),
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    query = select(Trade)
    if direction == "incoming":
        query = query.where(Trade.receiver_id == current_user.id)
    elif direction == "outgoing":
        query = query.where(Trade.sender_id == current_user.id)
    else:
        query = query.where(or_(
            Trade.sender_id == current_user.id,
            Trade.receiver_id == current_user.id
        ))
    if status is not None:
        query = query.where(Trade.status == status)
    query = query.order_by(Trade.created_at.desc(), Trade.id.desc())
    return db.scalars(query.offset(offset).limit(limit)).all()

@router.get("/{trade_id}", response_model=TradeResponse)
def get_trade(
    trade_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    trade = db.scalar(
        select(Trade).where(
            Trade.id == trade_id,
            or_(
                Trade.sender_id == current_user.id,
                Trade.receiver_id == current_user.id
            )
        )
    )
    if trade is None:
        raise HTTPException(status_code=404, detail="Trade not found")
    return trade

@router.get(
    "/compare/{first_listing_id}/{second_listing_id}",
    response_model=FairTradeResponse
)
def compare_listings(
    first_listing_id: int,
    second_listing_id: int,
    db: Session = Depends(get_db),
    viewer: User | None = Depends(get_optional_user)
):
    return compare_values(db, first_listing_id, second_listing_id, viewer)

def save_trade_action(db, trade_id, current_user, action):
    try:
        trade = process_trade(db, trade_id, current_user, action)
        db.commit()
    except Exception:
        db.rollback()
        raise

    db.refresh(trade)
    return trade

@router.patch("/{trade_id}/accept", response_model=TradeResponse)
def accept_trade(
    trade_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    return save_trade_action(db, trade_id, current_user, "accept")

@router.patch("/{trade_id}/reject", response_model=TradeResponse)
def reject_trade(
    trade_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    return save_trade_action(db, trade_id, current_user, "reject")

@router.patch("/{trade_id}/cancel", response_model=TradeResponse)
def cancel_trade(
    trade_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    return save_trade_action(db, trade_id, current_user, "cancel")

@router.patch("/{trade_id}/confirm", response_model=TradeResponse)
def confirm_trade(
    trade_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    return save_trade_action(db, trade_id, current_user, "confirm")
