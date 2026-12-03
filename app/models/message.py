from datetime import datetime
from uuid import UUID
from sqlalchemy import CheckConstraint, DateTime, ForeignKey, Index, Text, UniqueConstraint, Uuid, func
from sqlalchemy.orm import Mapped, mapped_column
from app.database.base import Base


class TradeMessage(Base):
    __tablename__ = "trade_messages"
    __table_args__ = (
        CheckConstraint("length(trim(body)) BETWEEN 1 AND 2000", name="message_body_length"),
        UniqueConstraint("trade_id", "sender_id", "client_id", name="uq_message_sender_client"),
        Index("ix_trade_messages_trade_id_id", "trade_id", "id"),
    )
    id: Mapped[int] = mapped_column(primary_key=True)
    trade_id: Mapped[int] = mapped_column(ForeignKey("trades.id", ondelete="CASCADE"))
    sender_id: Mapped[int] = mapped_column(ForeignKey("users.id"))
    client_id: Mapped[UUID] = mapped_column(Uuid)
    body: Mapped[str] = mapped_column(Text)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())
    read_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True))
