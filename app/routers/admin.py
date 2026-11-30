from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy import func, or_, select
from sqlalchemy.orm import Session, selectinload
from app.core.security import require_admin
from app.database.database import get_db
from app.models.user import User
from app.models.category import Category
from app.models.listing import Listing
from app.models.trade import Trade
from app.schemas.user import UserResponse
from app.schemas.admin import UserStatusUpdate, AdminStatisticsResponse
from app.schemas.trade import TradeResponse, TradeStatus
from app.schemas.listing import (
    ListingResponse, ListingPageResponse,
    ListingStatus, ListingStatusUpdate
)

router = APIRouter(
    prefix="/admin",
    tags=["Admin"],
    dependencies=[Depends(require_admin)]
)

@router.get("/users", response_model=list[UserResponse])
def get_users(
    limit: int = Query(default=20, ge=1, le=100),
    offset: int = Query(default=0, ge=0),
    db: Session = Depends(get_db)
):
    query = select(User).order_by(User.id.desc())
    return db.scalars(query.offset(offset).limit(limit)).all()

@router.patch("/users/{user_id}/status", response_model=UserResponse)
def change_user_status(
    user_id: int,
    data: UserStatusUpdate,
    db: Session = Depends(get_db),
    admin: User = Depends(require_admin)
):
    if user_id == admin.id and not data.is_active:
        raise HTTPException(
            status_code=400,
            detail="You cannot block your own account"
        )
    user = db.scalar(
        select(User).where(User.id == user_id).with_for_update()
        .execution_options(populate_existing=True)
    )
    if user is None:
        raise HTTPException(status_code=404, detail="User not found")
    user.is_active = data.is_active
    try:
        db.commit()
    except Exception:
        db.rollback()
        raise
    db.refresh(user)
    return user

@router.get("/listings", response_model=ListingPageResponse)
def get_admin_listings(
    status: ListingStatus | None = None,
    owner_id: int | None = Query(default=None, gt=0),
    limit: int = Query(default=20, ge=1, le=100),
    offset: int = Query(default=0, ge=0),
    db: Session = Depends(get_db)
):
    query = select(Listing)
    if status is not None:
        query = query.where(Listing.status == status)
    if owner_id is not None:
        query = query.where(Listing.owner_id == owner_id)
    total = db.scalar(
        select(func.count()).select_from(query.subquery())
    )
    query = query.options(selectinload(Listing.images))
    query = query.order_by(Listing.created_at.desc(), Listing.id.desc())
    items = db.scalars(query.offset(offset).limit(limit)).all()
    return {
        "items": items,
        "total": total,
        "limit": limit,
        "offset": offset
    }

@router.patch("/listings/{listing_id}/status", response_model=ListingResponse)
def moderate_listing(
    listing_id: int,
    data: ListingStatusUpdate,
    db: Session = Depends(get_db)
):
    listing = db.scalar(
        select(Listing).where(Listing.id == listing_id).with_for_update()
        .execution_options(populate_existing=True)
    )
    if listing is None:
        raise HTTPException(status_code=404, detail="Listing not found")
    if listing.status not in ("available", "paused"):
        raise HTTPException(
            status_code=409,
            detail="Reserved or traded listings cannot be moderated this way"
        )
    listing.status = data.status
    listing.is_admin_paused = data.status == "paused"
    try:
        db.commit()
    except Exception:
        db.rollback()
        raise
    db.refresh(listing)
    return listing

@router.get("/trades", response_model=list[TradeResponse])
def get_admin_trades(
    status: TradeStatus | None = None,
    user_id: int | None = Query(default=None, gt=0),
    limit: int = Query(default=20, ge=1, le=100),
    offset: int = Query(default=0, ge=0),
    db: Session = Depends(get_db)
):
    query = select(Trade)
    if status is not None:
        query = query.where(Trade.status == status)
    if user_id is not None:
        query = query.where(or_(Trade.sender_id == user_id, Trade.receiver_id == user_id))
    query = query.order_by(Trade.created_at.desc(), Trade.id.desc())
    return db.scalars(query.offset(offset).limit(limit)).all()

@router.get("/statistics", response_model=AdminStatisticsResponse)
def get_statistics(db: Session = Depends(get_db)):
    def count(model, *conditions):
        return db.scalar(
            select(func.count()).select_from(model).where(*conditions)
        )
    categories = db.execute(
        select(Category.id, Category.name, Category.slug, func.count(Listing.id))
        .outerjoin(Listing, Listing.category_id == Category.id)
        .group_by(Category.id, Category.name, Category.slug)
        .order_by(func.count(Listing.id).desc(), Category.id)
    ).all()
    category_counts = {row.slug: row[3] for row in categories}
    return AdminStatisticsResponse(
        users_count=count(User),
        listings_count=count(Listing),
        products_count=category_counts.get("products", 0),
        vehicles_count=category_counts.get("vehicles", 0),
        properties_count=category_counts.get("properties", 0),
        active_trades_count=count(
            Trade, Trade.status.in_(["pending", "accepted"])
        ),
        completed_trades_count=count(
            Trade, Trade.status == "completed"
        ),
        popular_categories=[
            {"category_id": row.id, "name": row.name, "slug": row.slug, "listings_count": row[3]}
            for row in categories if row[3] > 0
        ]
    )
