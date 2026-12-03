from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy import func, or_, select
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session, selectinload
from app.core.security import get_current_user
from app.database.database import get_db
from app.models.user import User
from app.models.listing import Listing
from app.models.trade import Trade
from app.schemas.user import UserUpdate, UserResponse, UserProfileResponse
from app.schemas.listing import ListingPageResponse
import logging
from fastapi import File, UploadFile, Response
from app.services.uploads import MEDIA_DIR, save_avatar_image

logger = logging.getLogger(__name__)

router = APIRouter(prefix="/users", tags=["Users"])

@router.get("/me", response_model=UserResponse)
def get_my_profile(current_user: User = Depends(get_current_user)):
    return current_user

@router.patch("/me", response_model=UserResponse)
def update_my_profile(
    data: UserUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    current_user = db.scalar(select(User).where(User.id == current_user.id).with_for_update().execution_options(populate_existing=True))
    changes = data.model_dump(exclude_unset=True)
    if "email" in changes and changes["email"] != current_user.email:
        current_user.is_email_verified = False
        current_user.email_verification_token_hash = None
        current_user.email_verification_expires_at = None
        current_user.password_reset_token_hash = None
        current_user.password_reset_expires_at = None
    for field, value in changes.items():
        setattr(current_user, field, value)
    try:
        db.commit()
    except IntegrityError:
        db.rollback()
        raise HTTPException(
            status_code=409,
            detail="Username or email already registered"
        )
    db.refresh(current_user)
    return current_user

@router.get("/{user_id}/listings", response_model=ListingPageResponse)
def get_user_listings(
    user_id: int,
    limit: int = Query(default=20, ge=1, le=100),
    offset: int = Query(default=0, ge=0),
    db: Session = Depends(get_db)
):
    user = db.get(User, user_id)
    if user is None or not user.is_active:
        raise HTTPException(status_code=404, detail="User not found")
    query = select(Listing).where(
        Listing.owner_id == user_id,
        Listing.status == "available"
    )
    total = db.scalar(select(func.count()).select_from(query.subquery()))
    query = query.options(selectinload(Listing.images))
    query = query.order_by(Listing.created_at.desc(), Listing.id.desc())
    items = db.scalars(query.offset(offset).limit(limit)).all()
    return {"items": items, "total": total, "limit": limit, "offset": offset}

@router.get("/{user_id}", response_model=UserProfileResponse)
def get_public_profile(user_id: int,db: Session = Depends(get_db)):
    user = db.get(User, user_id)
    if user is None or not user.is_active:
        raise HTTPException(status_code=404, detail="User not found")
    active_listing_count = db.scalar(
        select(func.count()).select_from(Listing).where(
            Listing.owner_id == user.id,
            Listing.status == "available"
        )
    )
    completed_trade_count = db.scalar(
        select(func.count()).select_from(Trade).where(
            or_(
                Trade.sender_id == user.id,
                Trade.receiver_id == user.id
            ),
            Trade.status == "completed"
        )
    )
    return UserProfileResponse(
        id=user.id,
        username=user.username,
        avatar_url=user.avatar_url,
        created_at=user.created_at,
        active_listing_count=active_listing_count,
        completed_trade_count=completed_trade_count
    )

def delete_avatar_file(image_url):
    if image_url and image_url.startswith("/media/avatars/"):
        filename = image_url.rsplit("/", 1)[-1]
        path = MEDIA_DIR / "avatars" / filename
        try:
            path.unlink(missing_ok=True)
        except OSError:
            logger.warning("Could not remove an old avatar file")

@router.post("/me/avatar", response_model=UserResponse)
async def upload_avatar(
    file: UploadFile = File(...),
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    path, image_url = await save_avatar_image(file)

    try:
        user = db.scalar(
            select(User).where(User.id == current_user.id)
            .with_for_update().execution_options(populate_existing=True)
        )
        if user is None:
            raise HTTPException(status_code=404, detail="User not found")

        old_avatar = user.avatar_url
        user.avatar_url = image_url

        db.flush()
        result = UserResponse.model_validate(user)
        db.commit()

    except Exception:
        db.rollback()
        delete_avatar_file(image_url)
        raise

    delete_avatar_file(old_avatar)
    return result

@router.delete("/me/avatar", status_code=204)
def remove_avatar(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    user = db.scalar(
        select(User).where(User.id == current_user.id)
        .with_for_update().execution_options(populate_existing=True)
    )
    if user is None:
        raise HTTPException(status_code=404, detail="User not found")
    old_avatar = user.avatar_url
    user.avatar_url = None
    try:
        db.commit()
    except Exception:
        db.rollback()
        raise
    delete_avatar_file(old_avatar)
    return Response(status_code=204)
