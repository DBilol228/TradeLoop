from datetime import datetime
from typing import Literal
from pydantic import BaseModel, ConfigDict, EmailStr, Field, model_validator

class UserCreate(BaseModel):
    username: str = Field(min_length=3, max_length=50)
    email: EmailStr
    password: str = Field(min_length=8, max_length=128)

class UserUpdate(BaseModel):
    username: str | None = Field(default=None, min_length=3, max_length=50)
    email: EmailStr | None = None

    @model_validator(mode="after")
    def validate_required_fields(self):
        for field in self.model_fields_set:
            if getattr(self, field) is None:
                raise ValueError(f"{field} cannot be null")
        return self

class UserPublicResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    id: int
    username: str
    avatar_url: str | None
    created_at: datetime

class UserResponse(UserPublicResponse):
    email: EmailStr
    role: Literal["user", "admin"]
    is_active: bool
    is_email_verified: bool

class UserProfileResponse(UserPublicResponse):
    active_listing_count: int = Field(ge=0)
    completed_trade_count: int = Field(ge=0)

class Token(BaseModel):
    access_token: str
    token_type: str = "bearer"
