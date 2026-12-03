from fastapi import APIRouter, Depends, HTTPException, Query, Response
from decimal import Decimal
from typing import Literal
from pydantic import ValidationError
import logging
from sqlalchemy import and_, case, func, or_, select
from sqlalchemy.orm import Session, selectinload
from sqlalchemy.exc import IntegrityError
from app.core.security import get_current_user, get_optional_user
from app.services.listing_access import public_listing_conditions, visible_listing
from app.services.listing_search import text_search
from app.database.database import get_db
from app.models.category import Category, Subcategory
from app.models.listing import Listing, ListingPreference
from app.models.product import ProductDetail
from app.models.vehicle import VehicleDetail
from app.models.property import PropertyDetail
from app.models.user import User
from app.schemas.listing import (
    ListingCreate, ListingResponse, ListingUpdate, ListingStatus,
    ListingPageResponse, ListingPreferencesUpdate, ListingStatusUpdate, ListingSummary
)
from app.schemas.product import ProductDetailCreate, ProductDetailUpdate
from app.schemas.vehicle import VehicleDetailCreate, VehicleDetailUpdate
from app.schemas.property import PropertyDetailCreate, PropertyDetailUpdate
from fastapi import File, Form, UploadFile
from app.models.listing import ListingImage
from app.schemas.listing import ListingImageResponse
from app.services.uploads import MEDIA_DIR, save_listing_image

router = APIRouter(prefix="/listings", tags=["Listings"])
logger = logging.getLogger(__name__)

def delete_image_file(image_url):
    if image_url.startswith("/media/listings/"):
        filename = image_url.rsplit("/", 1)[-1]
        path = MEDIA_DIR / "listings" / filename
        try:
            path.unlink(missing_ok=True)
        except OSError:
            logger.warning("Could not remove an old listing image")

def get_owned_listing(db, listing_id, current_user):
    listing = db.scalar(
        select(Listing).where(Listing.id == listing_id)
        .with_for_update().execution_options(populate_existing=True)
    )
    if listing is None:
        raise HTTPException(status_code=404, detail="Listing not found")
    if listing.owner_id != current_user.id:
        raise HTTPException(status_code=403, detail="This is not your listing")
    if listing.status not in ("available", "paused"):
        raise HTTPException(status_code=409, detail="Reserved or traded listings cannot be changed")
    return listing

def save_listing(db, listing):
    try:
        db.commit()
    except IntegrityError:
        db.rollback()
        raise HTTPException(status_code=409, detail="Listing conflicts with existing data")
    except Exception:
        db.rollback()
        raise
    db.refresh(listing)
    return listing

def update_details(db, listing, field, data, schema):
    details = getattr(listing, field)
    if details is None:
        raise HTTPException(status_code=400, detail="Details do not match this listing type")
    existing = {name: getattr(details, name) for name in schema.model_fields}
    changes = data.model_dump(exclude_unset=True)
    try:
        schema.model_validate(existing | changes)
    except ValidationError as error:
        raise HTTPException(
            status_code=422,
            detail=error.errors(include_url=False, include_context=False, include_input=False)
        )
    for name, value in changes.items():
        setattr(details, name, value)
    return save_listing(db, listing)

def listing_page(db, query, limit, offset):
    total = db.scalar(select(func.count()).select_from(query.order_by(None).subquery()))
    items = db.scalars(
        query.options(selectinload(Listing.images)).offset(offset).limit(limit)
    ).all()
    return {"items": items, "total": total, "limit": limit, "offset": offset}

def check_category(db, category_id, subcategory_id):
    category = db.get(Category, category_id)
    if category is None:
        raise HTTPException(status_code=404, detail="Category not found")
    if subcategory_id is not None:
        subcategory = db.get(Subcategory, subcategory_id)
        if subcategory is None or subcategory.category_id != category_id:
            raise HTTPException(
                status_code=400,
                detail="Subcategory does not belong to this category"
            )
    return category


async def save_editor(payload, files, db, current_user, listing_id=None):
    """Validate first, then commit core, details, preferences and uploads together."""
    files = files or []
    paths = []
    committed = False
    try:
        try:
            data = ListingCreate.model_validate_json(payload)
        except ValidationError as error:
            raise HTTPException(422, detail=error.errors(include_url=False, include_context=False, include_input=False))
        category = check_category(db, data.category_id, data.subcategory_id)
        detail_field, detail_class = {
            "products": ("product", ProductDetail),
            "vehicles": ("vehicle", VehicleDetail),
            "properties": ("property_detail", PropertyDetail),
        }[category.slug]
        detail = getattr(data, detail_field)
        if detail is None:
            raise HTTPException(400, detail="Details must match the listing category")
        for preference in data.preferences:
            check_category(db, preference.category_id, preference.subcategory_id)
        if len(files) > 10:
            raise HTTPException(400, detail="A listing can have up to 10 images")
        uploads = []
        for file in files:
            path, url = await save_listing_image(file)
            paths.append(path)
            uploads.append(url)
        if listing_id is None:
            listing = Listing(owner_id=current_user.id, category_id=data.category_id, subcategory_id=data.subcategory_id)
            db.add(listing)
        else:
            listing = get_owned_listing(db, listing_id, current_user)
            if (listing.category_id, listing.subcategory_id) != (data.category_id, data.subcategory_id):
                raise HTTPException(400, detail="An existing listing category cannot be changed")
        if len(listing.images) + len(uploads) > 10:
            raise HTTPException(400, detail="A listing can have up to 10 images")
        for name in ("title", "description", "estimated_value", "city", "condition"):
            setattr(listing, name, getattr(data, name))
        existing_detail = getattr(listing, detail_field)
        if existing_detail is None:
            setattr(listing, detail_field, detail_class(**detail.model_dump()))
        else:
            for name, value in detail.model_dump().items():
                setattr(existing_detail, name, value)
        listing.preferences = [ListingPreference(**value.model_dump()) for value in data.preferences]
        for url in uploads:
            listing.images.append(ListingImage(image_url=url))
        db.commit()
        committed = True
        db.refresh(listing)
        return listing
    except Exception:
        db.rollback()
        if not committed:
            for path in paths:
                path.unlink(missing_ok=True)
        raise
    finally:
        for file in files:
            await file.close()


@router.post("/save", response_model=ListingResponse, status_code=201)
async def create_listing_editor(payload: str = Form(...), files: list[UploadFile] | None = File(None),
                                db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    return await save_editor(payload, files, db, current_user)


@router.put("/{listing_id}/editor", response_model=ListingResponse)
async def update_listing_editor(listing_id: int, payload: str = Form(...), files: list[UploadFile] | None = File(None),
                                db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    return await save_editor(payload, files, db, current_user, listing_id)

@router.post("", response_model=ListingResponse, status_code=201)
def create_listing(
    data: ListingCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    category = check_category(db, data.category_id, data.subcategory_id)
    if category.slug == "products" and data.product is not None:
        details = ProductDetail(**data.product.model_dump())
        detail_field = "product"
    elif category.slug == "vehicles" and data.vehicle is not None:
        details = VehicleDetail(**data.vehicle.model_dump())
        detail_field = "vehicle"
    elif category.slug == "properties" and data.property_detail is not None:
        details = PropertyDetail(**data.property_detail.model_dump())
        detail_field = "property_detail"
    else:
        raise HTTPException(
            status_code=400,
            detail="Details must match the listing category"
        )
    for preference in data.preferences:
        check_category(
            db,
            preference.category_id,
            preference.subcategory_id
        )
    listing = Listing(
        **data.model_dump(
            exclude={"preferences", "product", "vehicle", "property_detail"}
        ),
        owner_id=current_user.id
    )
    setattr(listing, detail_field, details)
    listing.preferences = [
        ListingPreference(**preference.model_dump())
        for preference in data.preferences
    ]
    db.add(listing)
    try:
        db.commit()
    except Exception:
        db.rollback()
        raise
    db.refresh(listing)
    return listing

@router.get("", response_model=ListingPageResponse)
def get_listings(
    search: str | None = Query(default=None, min_length=1, max_length=150),
    category_id: int | None = Query(default=None, gt=0),
    subcategory_id: int | None = Query(default=None, gt=0),
    city: str | None = Query(default=None, min_length=1, max_length=100),
    condition: str | None = Query(default=None, min_length=1, max_length=50),
    min_value: Decimal | None = Query(default=None, ge=0),
    max_value: Decimal | None = Query(default=None, ge=0),
    brand: str | None = Query(default=None, min_length=1, max_length=100),
    model: str | None = Query(default=None, min_length=1, max_length=100),
    min_year: int | None = Query(default=None, ge=1800),
    max_year: int | None = Query(default=None, ge=1800),
    min_mileage: int | None = Query(default=None, ge=0),
    max_mileage: int | None = Query(default=None, ge=0),
    fuel_type: str | None = Query(default=None, min_length=1, max_length=50),
    transmission: str | None = Query(default=None, min_length=1, max_length=50),
    min_area: Decimal | None = Query(default=None, gt=0),
    max_area: Decimal | None = Query(default=None, gt=0),
    rooms: int | None = Query(default=None, ge=0),
    renovation: str | None = Query(default=None, min_length=1, max_length=100),
    sort: Literal["newest", "oldest", "value_asc", "value_desc"] = "newest",
    limit: int = Query(default=20, ge=1, le=100),
    offset: int = Query(default=0, ge=0),
    db: Session = Depends(get_db)
):
    for minimum, maximum, name in (
        (min_value, max_value, "value"), (min_year, max_year, "year"),
        (min_mileage, max_mileage, "mileage"), (min_area, max_area, "area")
    ):
        if minimum is not None and maximum is not None and minimum > maximum:
            raise HTTPException(status_code=422, detail=f"Minimum {name} cannot exceed maximum")
    query = select(Listing).where(*public_listing_conditions())
    if search:
        query = query.where(text_search(search))
    if category_id is not None:
        query = query.where(Listing.category_id == category_id)
    if subcategory_id is not None:
        query = query.where(Listing.subcategory_id == subcategory_id)
    if city:
        query = query.where(Listing.city == city)
    if condition:
        query = query.where(Listing.condition == condition)
    if min_value is not None:
        query = query.where(Listing.estimated_value >= min_value)
    if max_value is not None:
        query = query.where(Listing.estimated_value <= max_value)

    product_filters = []
    vehicle_filters = []
    property_filters = []
    for value, product_column, vehicle_column in (
        (brand, ProductDetail.brand, VehicleDetail.brand),
        (model, ProductDetail.model, VehicleDetail.model)
    ):
        if value:
            product_filters.append(product_column.icontains(value, autoescape=True))
            vehicle_filters.append(vehicle_column.icontains(value, autoescape=True))
    if min_year is not None:
        vehicle_filters.append(VehicleDetail.year >= min_year)
    if max_year is not None:
        vehicle_filters.append(VehicleDetail.year <= max_year)
    if min_mileage is not None:
        vehicle_filters.append(VehicleDetail.mileage >= min_mileage)
    if max_mileage is not None:
        vehicle_filters.append(VehicleDetail.mileage <= max_mileage)
    if fuel_type is not None:
        vehicle_filters.append(VehicleDetail.fuel_type == fuel_type)
    if transmission is not None:
        vehicle_filters.append(VehicleDetail.transmission == transmission)
    vehicle_only = any(value is not None for value in (
        min_year, max_year, min_mileage, max_mileage, fuel_type, transmission
    ))
    if vehicle_only:
        query = query.where(Listing.vehicle.has(and_(*vehicle_filters)))
    elif product_filters:
        query = query.where(or_(
            Listing.product.has(and_(*product_filters)),
            Listing.vehicle.has(and_(*vehicle_filters))
        ))
    if min_area is not None:
        property_filters.append(PropertyDetail.area >= min_area)
    if max_area is not None:
        property_filters.append(PropertyDetail.area <= max_area)
    if rooms is not None:
        property_filters.append(PropertyDetail.rooms == rooms)
    if renovation is not None:
        property_filters.append(PropertyDetail.renovation == renovation)
    if property_filters:
        query = query.where(Listing.property_detail.has(and_(*property_filters)))

    ordering = {
        "newest": Listing.created_at.desc(), "oldest": Listing.created_at.asc(),
        "value_asc": Listing.estimated_value.asc(), "value_desc": Listing.estimated_value.desc()
    }
    query = query.order_by(ordering[sort], Listing.id.desc())
    return listing_page(db, query, limit, offset)

@router.get("/mine", response_model=ListingPageResponse)
def get_my_listings(
    status: ListingStatus | None = None,
    limit: int = Query(default=20, ge=1, le=100),
    offset: int = Query(default=0, ge=0),
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    query = select(Listing).where(Listing.owner_id == current_user.id)
    if status is not None:
        query = query.where(Listing.status == status)
    return listing_page(db, query.order_by(Listing.created_at.desc(), Listing.id.desc()), limit, offset)

@router.patch("/{listing_id}/product", response_model=ListingResponse)
def update_product(
    listing_id: int, data: ProductDetailUpdate,
    db: Session = Depends(get_db), current_user: User = Depends(get_current_user)
):
    listing = get_owned_listing(db, listing_id, current_user)
    return update_details(db, listing, "product", data, ProductDetailCreate)

@router.patch("/{listing_id}/vehicle", response_model=ListingResponse)
def update_vehicle(
    listing_id: int, data: VehicleDetailUpdate,
    db: Session = Depends(get_db), current_user: User = Depends(get_current_user)
):
    listing = get_owned_listing(db, listing_id, current_user)
    return update_details(db, listing, "vehicle", data, VehicleDetailCreate)

@router.patch("/{listing_id}/property", response_model=ListingResponse)
def update_property(
    listing_id: int, data: PropertyDetailUpdate,
    db: Session = Depends(get_db), current_user: User = Depends(get_current_user)
):
    listing = get_owned_listing(db, listing_id, current_user)
    return update_details(db, listing, "property_detail", data, PropertyDetailCreate)

@router.patch("/{listing_id}/preferences", response_model=ListingResponse)
def update_preferences(
    listing_id: int, data: ListingPreferencesUpdate,
    db: Session = Depends(get_db), current_user: User = Depends(get_current_user)
):
    listing = get_owned_listing(db, listing_id, current_user)
    for preference in data.preferences:
        check_category(db, preference.category_id, preference.subcategory_id)
    listing.preferences = [ListingPreference(**item.model_dump()) for item in data.preferences]
    return save_listing(db, listing)

@router.patch("/{listing_id}/status", response_model=ListingResponse)
def update_listing_status(
    listing_id: int, data: ListingStatusUpdate,
    db: Session = Depends(get_db), current_user: User = Depends(get_current_user)
):
    listing = get_owned_listing(db, listing_id, current_user)
    if listing.is_admin_paused:
        raise HTTPException(
            status_code=403,
            detail="Only an admin can reactivate this listing"
        )
    listing.status = data.status
    return save_listing(db, listing)

@router.get("/{listing_id}/similar", response_model=list[ListingSummary])
def get_similar_listings(
    listing_id: int,
    limit: int = Query(default=12, ge=1, le=100),
    db: Session = Depends(get_db),
    viewer: User | None = Depends(get_optional_user)
):
    listing = visible_listing(db, listing_id, viewer)
    query = select(Listing).where(
        Listing.id != listing.id,
        Listing.owner_id != listing.owner_id,
        Listing.category_id == listing.category_id,
        *public_listing_conditions()
    ).options(selectinload(Listing.images))
    query = query.order_by(
        case((Listing.subcategory_id == listing.subcategory_id, 0), else_=1),
        case((Listing.city == listing.city, 0), else_=1),
        func.abs(Listing.estimated_value - listing.estimated_value),
        Listing.id.desc()
    )
    return db.scalars(query.limit(limit)).all()

@router.get("/{listing_id}", response_model=ListingResponse)
def get_listing(listing_id: int, db: Session = Depends(get_db), viewer: User | None = Depends(get_optional_user)):
    return visible_listing(db, listing_id, viewer)

@router.patch("/{listing_id}", response_model=ListingResponse)
def update_listing(
    listing_id: int,
    data: ListingUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    listing = get_owned_listing(db, listing_id, current_user)
    for field, value in data.model_dump(exclude_unset=True).items():
        setattr(listing, field, value)
    return save_listing(db, listing)

@router.delete("/{listing_id}", status_code=204)
def delete_listing(
    listing_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    listing = get_owned_listing(db, listing_id, current_user)
    image_urls = [image.image_url for image in listing.images]
    db.delete(listing)
    try:
        db.commit()
    except IntegrityError:
        db.rollback()
        raise HTTPException(
            status_code=409,
            detail="Listing is referenced by trade history and cannot be deleted"
        )
    for image_url in image_urls:
        delete_image_file(image_url)
    return Response(status_code=204)

@router.post(
    "/{listing_id}/images",
    response_model=list[ListingImageResponse],
    status_code=201
)
async def upload_listing_images(
    listing_id: int,
    files: list[UploadFile] = File(...),
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    saved_paths = []
    try:
        listing = get_owned_listing(db, listing_id, current_user)
        if not files or len(listing.images) + len(files) > 10:
            raise HTTPException(
                status_code=400,
                detail="A listing can have up to 10 images"
            )
        images = []
        for file in files:
            path, image_url = await save_listing_image(file)
            saved_paths.append(path)

            image = ListingImage(
                listing_id=listing.id,
                image_url=image_url
            )
            db.add(image)
            images.append(image)
        db.flush()
        result = [
            ListingImageResponse.model_validate(image)
            for image in images
        ]
        db.commit()
        return result
    except Exception:
        db.rollback()
        for path in saved_paths:
            path.unlink(missing_ok=True)
        raise
    finally:
        for file in files:
            await file.close()

@router.delete("/{listing_id}/images/{image_id}", status_code=204)
def delete_listing_image(
    listing_id: int,
    image_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    get_owned_listing(db, listing_id, current_user)
    image = db.scalar(
        select(ListingImage).where(
            ListingImage.id == image_id,
            ListingImage.listing_id == listing_id
        )
    )
    if image is None:
        raise HTTPException(status_code=404, detail="Image not found")
    image_url = image.image_url
    db.delete(image)
    db.commit()
    delete_image_file(image_url)
    return Response(status_code=204)
