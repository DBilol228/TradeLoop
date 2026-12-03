from datetime import datetime
from typing import Literal
from pydantic import BaseModel, ConfigDict, Field

class ReportCreate(BaseModel):
    model_config = ConfigDict(extra='forbid',str_strip_whitespace=True)
    reason: str = Field(min_length=10,max_length=2000)

class ReportDecision(BaseModel):
    model_config = ConfigDict(extra='forbid',str_strip_whitespace=True)
    status: Literal['resolved','dismissed']
    response: str = Field(min_length=5,max_length=2000)

class ReportResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    id: int
    listing_id: int | None
    listing_title: str
    reason: str
    status: str
    response: str | None
    created_at: datetime
    reviewed_at: datetime | None
