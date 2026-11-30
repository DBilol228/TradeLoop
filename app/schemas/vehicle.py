from datetime import datetime, timezone
from decimal import Decimal
from pydantic import BaseModel, ConfigDict, Field, field_validator

class VehicleDetailCreate(BaseModel):
    brand: str | None = Field(default=None, max_length=100)
    model: str | None = Field(default=None, max_length=100)
    year: int | None = Field(default=None, ge=1800)
    mileage: int | None = Field(default=None, ge=0)
    color: str | None = Field(default=None, max_length=50)
    fuel_type: str | None = Field(default=None, max_length=50)
    transmission: str | None = Field(default=None, max_length=50)
    engine_volume: Decimal | None = Field(default=None, gt=0, max_digits=5, decimal_places=2)

    @field_validator("year")
    @classmethod
    def validate_year(cls, value):
        if value is not None and value > datetime.now(timezone.utc).year + 1:
            raise ValueError("Invalid vehicle year")
        return value

class VehicleDetailResponse(VehicleDetailCreate):
    model_config = ConfigDict(from_attributes=True)
    listing_id: int

class VehicleDetailUpdate(VehicleDetailCreate):
    pass
