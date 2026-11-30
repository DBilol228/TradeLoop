from sqlalchemy.orm import Session
from app.models.notification import Notification

def create_notification(
    db: Session,
    user_id: int,
    event_type: str,
    message: str,
    trade_id: int | None = None
):
    notification = Notification(
        user_id=user_id,
        trade_id=trade_id,
        event_type=event_type,
        message=message
    )
    db.add(notification)
    return notification