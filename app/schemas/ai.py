from decimal import Decimal
from typing import Literal
from pydantic import BaseModel, ConfigDict, Field
from app.services.assistant import SearchInput
from app.schemas.listing import ListingPageResponse


class AISearchRequest(SearchInput):
    query: str = Field(min_length=1, max_length=150)
    limit: int = Field(default=12, ge=1, le=100)
    offset: int = Field(default=0, ge=0, le=10000)
    sort: Literal["newest", "oldest", "value_asc", "value_desc"] = "newest"
    condition: str | None = Field(default=None, max_length=50)
    brand: str | None = Field(default=None, max_length=100)
    model: str | None = Field(default=None, max_length=100)
    min_year: int | None = Field(default=None, ge=1800)
    max_year: int | None = Field(default=None, ge=1800)
    min_mileage: int | None = Field(default=None, ge=0)
    max_mileage: int | None = Field(default=None, ge=0)
    fuel_type: str | None = Field(default=None, max_length=50)
    transmission: str | None = Field(default=None, max_length=50)
    min_area: Decimal | None = Field(default=None, gt=0)
    max_area: Decimal | None = Field(default=None, gt=0)
    rooms: int | None = Field(default=None, ge=0)
    renovation: str | None = Field(default=None, max_length=100)


class SearchExpansion(BaseModel):
    model_config = ConfigDict(extra="forbid")
    terms: list[str] = Field(min_length=1, max_length=8)


class AISearchResponse(ListingPageResponse):
    mode: Literal["ai", "literal_fallback"]
    terms: list[str]


class ListingDraft(BaseModel):
    model_config = ConfigDict(extra="forbid", str_strip_whitespace=True)
    title: str = Field(max_length=150)
    description: str = Field(max_length=2000)
    category_id: int | None = Field(default=None, gt=0)
    subcategory_id: int | None = Field(default=None, gt=0)
    brand: str | None = Field(default=None, max_length=100)
    model: str | None = Field(default=None, max_length=100)
    estimated_value: Decimal | None = Field(default=None, ge=0, le=999999999999, max_digits=14, decimal_places=2)
    confidence: Literal["low", "medium", "high"] = "low"
    note: str = Field(default="", max_length=500)
