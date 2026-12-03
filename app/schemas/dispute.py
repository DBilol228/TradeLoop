from datetime import datetime
from typing import Literal
from pydantic import BaseModel, ConfigDict, Field


class DisputeCreate(BaseModel):
    model_config = ConfigDict(extra="forbid", str_strip_whitespace=True)
    reason: str = Field(min_length=10, max_length=2000)


class DisputeDecision(BaseModel):
    model_config = ConfigDict(extra="forbid", str_strip_whitespace=True)
    status: Literal["resolved", "dismissed", "cancelled"]
    response: str = Field(min_length=10, max_length=2000)


class DisputeResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    id: int
    trade_id: int
    opened_by: int
    reason: str
    status: Literal["open", "resolved", "dismissed", "cancelled"]
    response: str | None
    created_at: datetime
    reviewed_at: datetime | None
