from decimal import Decimal
from typing import Literal
from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy import func, or_, select
from sqlalchemy.orm import Session, selectinload
from app.database.database import get_db
from app.models.category import Category
from app.models.listing import Listing
from app.models.vehicle import VehicleDetail
from app.schemas.listing import ListingPageResponse

router = APIRouter(prefix="/vehicles", tags=["Vehicles"])

@router.get("", response_model=ListingPageResponse)
def get_vehicles(
    search: str | None = Query(default=None, min_length=1, max_length=150),
    subcategory_id: int | None = Query(default=None, gt=0),
    brand: str | None = Query(default=None, min_length=1, max_length=100),
    model: str | None = Query(default=None, min_length=1, max_length=100),
    min_year: int | None = Query(default=None, ge=1800),
    max_year: int | None = Query(default=None, ge=1800),
    min_mileage: int | None = Query(default=None, ge=0),
    max_mileage: int | None = Query(default=None, ge=0),
    fuel_type: str | None = Query(default=None, min_length=1, max_length=50),
    transmission: str | None = Query(default=None, min_length=1, max_length=50),
    city: str | None = Query(default=None, min_length=1, max_length=100),
    min_value: Decimal | None = Query(default=None, ge=0),
    max_value: Decimal | None = Query(default=None, ge=0),
    sort: Literal["newest", "oldest", "value_asc", "value_desc"] = "newest",
    limit: int = Query(default=20, ge=1, le=100),
    offset: int = Query(default=0, ge=0),
    db: Session = Depends(get_db)
):
    for minimum, maximum, name in (
        (min_value, max_value, "value"),
        (min_year, max_year, "year"),
        (min_mileage, max_mileage, "mileage")
    ):
        if minimum is not None and maximum is not None:
            if minimum > maximum:
                raise HTTPException(
                    status_code=422,
                    detail=f"Minimum {name} cannot exceed maximum"
                )
    query = (
        select(Listing)
        .join(Category, Listing.category_id == Category.id)
        .join(VehicleDetail, VehicleDetail.listing_id == Listing.id)
        .where(
            Category.slug == "vehicles",
            Listing.status == "available"
        )
    )
    if search:
        query = query.where(or_(
            Listing.title.icontains(search, autoescape=True),
            Listing.description.icontains(search, autoescape=True)
        ))
    if subcategory_id is not None:
        query = query.where(Listing.subcategory_id == subcategory_id)
    if brand:
        query = query.where(VehicleDetail.brand.icontains(brand, autoescape=True))
    if model:
        query = query.where(VehicleDetail.model.icontains(model, autoescape=True))
    if min_year is not None:
        query = query.where(VehicleDetail.year >= min_year)
    if max_year is not None:
        query = query.where(VehicleDetail.year <= max_year)
    if min_mileage is not None:
        query = query.where(VehicleDetail.mileage >= min_mileage)
    if max_mileage is not None:
        query = query.where(VehicleDetail.mileage <= max_mileage)
    if fuel_type:
        query = query.where(VehicleDetail.fuel_type == fuel_type)
    if transmission:
        query = query.where(VehicleDetail.transmission == transmission)
    if city:
        query = query.where(Listing.city == city)
    if min_value is not None:
        query = query.where(Listing.estimated_value >= min_value)
    if max_value is not None:
        query = query.where(Listing.estimated_value <= max_value)
    total = db.scalar(
        select(func.count()).select_from(query.subquery())
    )
    ordering = {
        "newest": Listing.created_at.desc(),
        "oldest": Listing.created_at.asc(),
        "value_asc": Listing.estimated_value.asc(),
        "value_desc": Listing.estimated_value.desc()
    }
    query = query.options(selectinload(Listing.images))
    query = query.order_by(ordering[sort], Listing.id.desc())
    items = db.scalars(query.offset(offset).limit(limit)).all()
    return {
        "items": items,
        "total": total,
        "limit": limit,
        "offset": offset
    }