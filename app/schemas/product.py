from pydantic import BaseModel, ConfigDict, Field

class ProductDetailCreate(BaseModel):
    brand: str | None = Field(default=None, max_length=100)
    model: str | None = Field(default=None, max_length=100)

class ProductDetailResponse(ProductDetailCreate):
    model_config = ConfigDict(from_attributes=True)
    listing_id: int

class ProductDetailUpdate(ProductDetailCreate):
    pass