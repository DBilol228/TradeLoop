from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session
from app.core.security import get_current_user
from app.database.database import get_db
from app.models.user import User
from app.schemas.listing import MatchResponse
from app.services.matching import find_matches

router = APIRouter(prefix="/matches", tags=["SmartSwap"])

@router.get("/{listing_id}", response_model=list[MatchResponse])
def get_matches(
    listing_id: int,
    limit: int = Query(default=20, ge=1, le=100),
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    return find_matches(db, listing_id, current_user, limit)