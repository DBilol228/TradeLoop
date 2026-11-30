from typing import Literal
from pydantic import BaseModel, ConfigDict, Field
from app.schemas.listing import ListingSummary


class ChatMessage(BaseModel):
    model_config = ConfigDict(extra="forbid", str_strip_whitespace=True)
    role: Literal["user", "assistant"]
    content: str = Field(min_length=1, max_length=4000)


class AssistantRequest(BaseModel):
    model_config = ConfigDict(extra="forbid", str_strip_whitespace=True)
    message: str = Field(min_length=1, max_length=2000)
    history: list[ChatMessage] = Field(default_factory=list, max_length=10)
    language: Literal["en", "ru", "tg"] = "ru"
    listing_id: int | None = Field(default=None, gt=0)


class AssistantResponse(BaseModel):
    answer: str
    listings: list[ListingSummary] = Field(default_factory=list)


class AssistantStatus(BaseModel):
    configured: bool
