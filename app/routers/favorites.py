from fastapi import APIRouter, Depends, HTTPException, Query, Response
from sqlalchemy import and_, select
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session, selectinload
from app.core.security import get_current_user
from app.database.database import get_db
from app.models.favorite import Favorite
from app.models.listing import Listing
from app.models.user import User
from app.schemas.favorite import FavoriteCreate, FavoriteResponse
from app.services.listing_access import visible_listing, public_listing_conditions

router = APIRouter(prefix="/favorites", tags=["Favorites"])

@router.post("", response_model=FavoriteResponse, status_code=201)
def add_favorite(
    data: FavoriteCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    listing = visible_listing(db, data.listing_id, current_user)
    favorite = Favorite(
        user_id=current_user.id,
        listing_id=data.listing_id
    )
    db.add(favorite)
    try:
        db.commit()
    except IntegrityError:
        db.rollback()
        raise HTTPException(
            status_code=409,
            detail="Listing already saved or no longer exists"
        )
    db.refresh(favorite)
    return favorite

@router.get("", response_model=list[FavoriteResponse])
def get_favorites(
    category_id: int | None = Query(default=None, gt=0),
    limit: int = Query(default=20, ge=1, le=100),
    offset: int = Query(default=0, ge=0),
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    query = select(Favorite).where(
        Favorite.user_id == current_user.id,
        Favorite.listing.has(and_(*public_listing_conditions()))
    )
    if category_id is not None:
        query = query.where(
            Favorite.listing.has(Listing.category_id == category_id)
        )
    query = query.options(
        selectinload(Favorite.listing).selectinload(Listing.images)
    )
    query = query.order_by(Favorite.created_at.desc(), Favorite.id.desc())
    return db.scalars(query.offset(offset).limit(limit)).all()

@router.delete("/{listing_id}", status_code=204)
def remove_favorite(
    listing_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    favorite = db.scalar(
        select(Favorite).where(
            Favorite.user_id == current_user.id,
            Favorite.listing_id == listing_id
        )
    )
    if favorite is None:
        raise HTTPException(status_code=404, detail="Favorite not found")
    db.delete(favorite)
    db.commit()
    return Response(status_code=204)
