from datetime import datetime
from decimal import Decimal
from typing import Literal
from pydantic import BaseModel, ConfigDict, Field, model_validator

TradeStatus = Literal["pending", "accepted", "rejected", "cancelled", "completed"]

class TradeCreate(BaseModel):
    offered_listing_id: int | None = Field(default=None, gt=0)
    requested_listing_id: int | None = Field(default=None, gt=0)
    offered_listing_ids: list[int] = Field(default_factory=list, max_length=10)
    requested_listing_ids: list[int] = Field(default_factory=list, max_length=10)
    comment: str | None = Field(default=None, max_length=2000)

    @model_validator(mode="after")
    def validate_listings(self):
        for side in ("offered", "requested"):
            single = getattr(self, side + "_listing_id")
            ids = getattr(self, side + "_listing_ids") or ([single] if single else [])
            if not ids or len(ids) != len(set(ids)) or any(type(i) is not int or i <= 0 for i in ids):
                raise ValueError("Choose 1 to 10 distinct listings on each side")
            if single is not None and single != ids[0]:
                raise ValueError("Conflicting listing IDs")
            setattr(self, side + "_listing_ids", ids)
            setattr(self, side + "_listing_id", ids[0])
        if set(self.offered_listing_ids) & set(self.requested_listing_ids):
            raise ValueError("The same listing cannot appear on both sides")
        return self

class TradeResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    id: int
    sender_id: int
    receiver_id: int
    offered_listing_id: int
    requested_listing_id: int
    offered_listing_ids: list[int]
    requested_listing_ids: list[int]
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
