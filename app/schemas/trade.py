from datetime import datetime
from decimal import Decimal
from typing import Literal
from pydantic import BaseModel, ConfigDict, Field, model_validator

TradeStatus = Literal["pending", "accepted", "rejected", "cancelled", "completed"]

class TradeCreate(BaseModel):
    offered_listing_id: int = Field(gt=0)
    requested_listing_id: int = Field(gt=0)
    comment: str | None = Field(default=None, max_length=2000)

    @model_validator(mode="after")
    def validate_listings(self):
        if self.offered_listing_id == self.requested_listing_id:
            raise ValueError("Choose two different listings")
        return self

class TradeResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    id: int
    sender_id: int
    receiver_id: int
    offered_listing_id: int
    requested_listing_id: int
    comment: str | None
    status: TradeStatus
    sender_confirmed: bool
    receiver_confirmed: bool
    created_at: datetime
    completed_at: datetime | None

class FairTradeResponse(BaseModel):
    offered_value: Decimal
    requested_value: Decimal
    value_difference: Decimal
    percentage_difference: Decimal | None
    closeness_score: int = Field(ge=0, le=100)
    currency: Literal["USD"] = "USD"
