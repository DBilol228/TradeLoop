from datetime import datetime
from pydantic import BaseModel, ConfigDict, Field, field_validator
from app.schemas.user import UserPublicResponse


class ReviewCreate(BaseModel):
    model_config = ConfigDict(extra="forbid", str_strip_whitespace=True)
    rating: int = Field(ge=1, le=5, strict=True)
    comment: str | None = Field(default=None, max_length=2000)

    @field_validator("comment")
    @classmethod
    def empty_comment(cls, value):
        return value or None


class ReviewResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    id: int
    author: UserPublicResponse
    recipient_id: int
    rating: int
    comment: str | None
    created_at: datetime


class ReviewPage(BaseModel):
    items: list[ReviewResponse]
    total: int
    average_rating: float | None
    limit: int
    offset: int
