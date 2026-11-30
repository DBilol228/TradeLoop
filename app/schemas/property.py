from decimal import Decimal
from pydantic import BaseModel, ConfigDict, Field, model_validator

class PropertyDetailCreate(BaseModel):
    area: Decimal = Field(gt=0, max_digits=12, decimal_places=2)
    rooms: int | None = Field(default=None, ge=0)
    bathrooms: int | None = Field(default=None, ge=0)
    floor: int | None = None
    total_floors: int | None = Field(default=None, gt=0)
    renovation: str | None = Field(default=None, max_length=100)

    @model_validator(mode="after")
    def validate_floors(self):
        if self.floor is not None and self.total_floors is not None and self.floor > self.total_floors:
            raise ValueError("Floor cannot exceed total floors")
        return self

class PropertyDetailResponse(PropertyDetailCreate):
    model_config = ConfigDict(from_attributes=True)
    listing_id: int

class PropertyDetailUpdate(PropertyDetailCreate):
    area: Decimal | None = Field(default=None, gt=0, max_digits=12, decimal_places=2)

    @model_validator(mode="after")
    def validate_area(self):
        if "area" in self.model_fields_set and self.area is None:
            raise ValueError("Area cannot be null")
        return self
