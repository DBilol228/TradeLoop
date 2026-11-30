from datetime import datetime
from pydantic import BaseModel, ConfigDict, Field
from app.schemas.listing import ListingSummary

class FavoriteCreate(BaseModel):
    listing_id: int = Field(gt=0)

class FavoriteResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    id: int
    listing: ListingSummary
    created_at: datetime
