from datetime import datetime
from decimal import Decimal
from typing import Literal
from pydantic import BaseModel, ConfigDict, Field, model_validator
from app.schemas.product import ProductDetailCreate, ProductDetailResponse
from app.schemas.vehicle import VehicleDetailCreate, VehicleDetailResponse
from app.schemas.property import PropertyDetailCreate, PropertyDetailResponse

ListingStatus = Literal["available", "reserved", "paused", "traded"]

class ListingPreferenceCreate(BaseModel):
    category_id: int = Field(gt=0)
    subcategory_id: int | None = Field(default=None, gt=0)
    condition: str | None = Field(default=None, max_length=50)

class ListingPreferenceResponse(ListingPreferenceCreate):
    model_config = ConfigDict(from_attributes=True)
    id: int

class ListingImageResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    id: int
    image_url: str

class ListingCreate(BaseModel):
    title: str = Field(min_length=3, max_length=150)
    description: str = Field(min_length=10, max_length=10000)
    category_id: int = Field(gt=0)
    subcategory_id: int | None = Field(default=None, gt=0)
    estimated_value: Decimal = Field(ge=0, max_digits=14, decimal_places=2)
    city: str = Field(min_length=1, max_length=100)
    condition: str | None = Field(default=None, max_length=50)
    preferences: list[ListingPreferenceCreate] = Field(default_factory=list)
    product: ProductDetailCreate | None = None
    vehicle: VehicleDetailCreate | None = None
    property_detail: PropertyDetailCreate | None = None
    @model_validator(mode="after")
    def validate_details(self):
        details = [self.product, self.vehicle, self.property_detail]
        if sum(item is not None for item in details) != 1:
            raise ValueError("Provide exactly one: product, vehicle, property_detail")
        return self

class ListingSummary(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    id: int
    owner_id: int
    category_id: int
    subcategory_id: int | None
    title: str
    estimated_value: Decimal
    city: str
    condition: str | None
    status: ListingStatus
    created_at: datetime
    images: list[ListingImageResponse] = Field(default_factory=list)

class ListingResponse(ListingSummary):
    description: str
    preferences: list[ListingPreferenceResponse] = Field(default_factory=list)
    product: ProductDetailResponse | None = None
    vehicle: VehicleDetailResponse | None = None
    property_detail: PropertyDetailResponse | None = None

class MatchResponse(BaseModel):
    listing: ListingSummary
    score: int = Field(ge=0, le=100)
    reasons: list[str]
    value_difference: Decimal

class ListingUpdate(BaseModel):
    title: str | None = Field(default=None, min_length=3, max_length=150)
    description: str | None = Field(default=None, min_length=10, max_length=10000)
    estimated_value: Decimal | None = Field(
        default=None, ge=0, max_digits=14, decimal_places=2
    )
    city: str | None = Field(default=None, min_length=1, max_length=100)
    condition: str | None = Field(default=None, max_length=50)
    @model_validator(mode="after")
    def validate_required_fields(self):
        for field in self.model_fields_set:
            if field != "condition" and getattr(self, field) is None:
                raise ValueError(f"{field} cannot be null")
        return self

class ListingPreferencesUpdate(BaseModel):
    preferences: list[ListingPreferenceCreate]

class ListingStatusUpdate(BaseModel):
    status: Literal["available", "paused"]

class ListingPageResponse(BaseModel):
    items: list[ListingSummary]
    total: int = Field(ge=0)
    limit: int = Field(ge=1, le=100)
    offset: int = Field(ge=0)
