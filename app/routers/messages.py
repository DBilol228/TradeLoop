from fastapi import APIRouter, Depends, HTTPException, Query, Response
from sqlalchemy import func, or_, select, update
from sqlalchemy.orm import Session
from app.core.security import get_current_user
from app.database.database import get_db
from app.models.message import TradeMessage
from app.models.trade import Trade
from app.models.user import User
from app.schemas.message import MessageCreate, MessageRead, MessageResponse, UnreadMessages

router = APIRouter(tags=["Trade chat"])


def participant_trade(db, trade_id, user, lock=False):
    query = select(Trade).where(Trade.id == trade_id, or_(Trade.sender_id == user.id, Trade.receiver_id == user.id))
    if lock:
        query = query.with_for_update()
    trade = db.scalar(query)
    if trade is None:
        raise HTTPException(404, detail="Trade not found")
    return trade


@router.get("/chat/unread", response_model=UnreadMessages)
def unread_messages(db: Session = Depends(get_db), user: User = Depends(get_current_user)):
    rows = db.execute(select(TradeMessage.trade_id, func.count(TradeMessage.id)).join(Trade, Trade.id == TradeMessage.trade_id).where(
        or_(Trade.sender_id == user.id, Trade.receiver_id == user.id),
        TradeMessage.sender_id != user.id, TradeMessage.read_at.is_(None)
    ).group_by(TradeMessage.trade_id)).all()
    counts = dict(rows)
    return UnreadMessages(total=sum(counts.values()), trades=counts)


@router.get("/trades/{trade_id}/messages", response_model=list[MessageResponse])
def get_messages(trade_id: int, before_id: int | None = Query(default=None, gt=0), after_id: int | None = Query(default=None, ge=0),
                 limit: int = Query(default=50, ge=1, le=100), db: Session = Depends(get_db), user: User = Depends(get_current_user)):
    participant_trade(db, trade_id, user)
    if before_id is not None and after_id is not None:
        raise HTTPException(422, detail="Use before_id or after_id")
    query = select(TradeMessage).where(TradeMessage.trade_id == trade_id)
    if after_id is not None:
        return db.scalars(query.where(TradeMessage.id > after_id).order_by(TradeMessage.id).limit(limit)).all()
    if before_id is not None:
        query = query.where(TradeMessage.id < before_id)
    rows = db.scalars(query.order_by(TradeMessage.id.desc()).limit(limit)).all()
    return list(reversed(rows))


@router.post("/trades/{trade_id}/messages", response_model=MessageResponse, status_code=201)
def send_message(trade_id: int, data: MessageCreate, response: Response, db: Session = Depends(get_db), user: User = Depends(get_current_user)):
    trade = participant_trade(db, trade_id, user, lock=True)
    other_id = trade.receiver_id if trade.sender_id == user.id else trade.sender_id
    other = db.get(User, other_id)
    if other is None or not other.is_active:
        raise HTTPException(403, detail="Chat participant unavailable")
    previous = db.scalar(select(TradeMessage).where(TradeMessage.trade_id == trade_id, TradeMessage.sender_id == user.id, TradeMessage.client_id == data.client_id))
    if previous is not None:
        if previous.trade_id != trade_id or previous.body != data.body:
            raise HTTPException(409, detail="Message request already used")
        response.status_code = 200
        return previous
    message = TradeMessage(trade_id=trade_id, sender_id=user.id, body=data.body, client_id=data.client_id)
    db.add(message)
    db.commit()
    db.refresh(message)
    return message


@router.post("/trades/{trade_id}/messages/read", status_code=204)
def read_messages(trade_id: int, data: MessageRead, db: Session = Depends(get_db), user: User = Depends(get_current_user)):
    participant_trade(db, trade_id, user)
    if db.scalar(select(TradeMessage.id).where(TradeMessage.id == data.through_id, TradeMessage.trade_id == trade_id)) is None:
        raise HTTPException(404, detail="Message not found")
    db.execute(update(TradeMessage).where(TradeMessage.trade_id == trade_id, TradeMessage.id <= data.through_id,
        TradeMessage.sender_id != user.id, TradeMessage.read_at.is_(None)).values(read_at=func.now()))
    db.commit()
    return Response(status_code=204)
