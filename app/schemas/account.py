from typing import Literal
from pydantic import BaseModel, ConfigDict, EmailStr, Field


class EmailLanguage(BaseModel):
    model_config = ConfigDict(extra="forbid", str_strip_whitespace=True)
    language: Literal["en", "ru", "tg"] = "ru"


class PasswordResetEmail(EmailLanguage):
    email: EmailStr


class AccountToken(BaseModel):
    model_config = ConfigDict(extra="forbid")
    token: str = Field(min_length=43, max_length=43, pattern=r"^[A-Za-z0-9_-]+$")


class PasswordReset(AccountToken):
    new_password: str = Field(min_length=8, max_length=128)


class AccountAction(BaseModel):
    message: str
    delivery: Literal["local", "smtp"] | None = None
