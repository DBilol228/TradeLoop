from datetime import datetime
from uuid import UUID
from pydantic import BaseModel, ConfigDict, Field


class MessageCreate(BaseModel):
    model_config = ConfigDict(extra="forbid", str_strip_whitespace=True)
    body: str = Field(min_length=1, max_length=2000)
    client_id: UUID


class MessageResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    id: int
    trade_id: int
    sender_id: int
    body: str
    created_at: datetime
    read_at: datetime | None


class MessageRead(BaseModel):
    model_config = ConfigDict(extra="forbid")
    through_id: int = Field(gt=0)


class UnreadMessages(BaseModel):
    total: int
    trades: dict[int, int]
