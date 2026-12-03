from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy import func, select
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session, joinedload
from app.core.security import get_current_user
from app.database.database import get_db
from app.models.review import Review
from app.models.user import User
from app.routers.messages import participant_trade
from app.schemas.review import ReviewCreate, ReviewPage, ReviewResponse

router = APIRouter(tags=["Reviews"])


@router.post("/trades/{trade_id}/reviews", response_model=ReviewResponse, status_code=201)
def create_review(trade_id: int, data: ReviewCreate, db: Session = Depends(get_db), user: User = Depends(get_current_user)):
    trade = participant_trade(db, trade_id, user, lock=True)
    if trade.status != "completed":
        raise HTTPException(409, detail="Reviews require a completed exchange")
    if db.scalar(select(Review.id).where(Review.trade_id == trade_id, Review.author_id == user.id)) is not None:
        raise HTTPException(409, detail="Review already submitted")
    recipient_id = trade.receiver_id if user.id == trade.sender_id else trade.sender_id
    review = Review(trade_id=trade_id, author_id=user.id, recipient_id=recipient_id, rating=data.rating, comment=data.comment)
    db.add(review)
    try:
        db.commit()
    except IntegrityError:
        db.rollback()
        raise HTTPException(409, detail="Review already submitted")
    return db.scalar(select(Review).where(Review.id == review.id).options(joinedload(Review.author)))


@router.get("/trades/{trade_id}/reviews", response_model=list[ReviewResponse])
def trade_reviews(trade_id: int, db: Session = Depends(get_db), user: User = Depends(get_current_user)):
    participant_trade(db, trade_id, user)
    return db.scalars(select(Review).where(Review.trade_id == trade_id).options(joinedload(Review.author)).order_by(Review.id)).all()


@router.get("/users/{user_id}/reviews", response_model=ReviewPage)
def user_reviews(user_id: int, limit: int = Query(default=10, ge=1, le=100), offset: int = Query(default=0, ge=0), db: Session = Depends(get_db)):
    user = db.get(User, user_id)
    if user is None or not user.is_active:
        raise HTTPException(404, detail="User not found")
    total, average = db.execute(select(func.count(Review.id), func.avg(Review.rating)).where(Review.recipient_id == user_id)).one()
    items = db.scalars(select(Review).where(Review.recipient_id == user_id).options(joinedload(Review.author))
        .order_by(Review.id.desc()).offset(offset).limit(limit)).all()
    return ReviewPage(items=items, total=total, average_rating=round(float(average), 2) if average is not None else None, limit=limit, offset=offset)
