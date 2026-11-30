from datetime import datetime
from pydantic import BaseModel, ConfigDict, Field

class NotificationResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    id: int
    trade_id: int | None
    event_type: str
    message: str
    is_read: bool
    created_at: datetime

class UnreadCountResponse(BaseModel):
    unread_count: int = Field(ge=0)
