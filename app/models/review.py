from datetime import datetime
from sqlalchemy import CheckConstraint, DateTime, ForeignKey, Index, Text, UniqueConstraint, func
from sqlalchemy.orm import Mapped, mapped_column, relationship
from app.database.base import Base


class Review(Base):
    __tablename__ = "reviews"
    __table_args__ = (
        CheckConstraint("rating BETWEEN 1 AND 5", name="review_rating_range"),
        CheckConstraint("author_id != recipient_id", name="review_not_self"),
        CheckConstraint("comment IS NULL OR length(comment) BETWEEN 1 AND 2000", name="review_comment_length"),
        UniqueConstraint("trade_id", "author_id", name="uq_review_trade_author"),
        Index("ix_reviews_recipient_id_id", "recipient_id", "id"),
    )
    id: Mapped[int] = mapped_column(primary_key=True)
    trade_id: Mapped[int] = mapped_column(ForeignKey("trades.id"))
    author_id: Mapped[int] = mapped_column(ForeignKey("users.id"))
    recipient_id: Mapped[int] = mapped_column(ForeignKey("users.id"))
    rating: Mapped[int] = mapped_column()
    comment: Mapped[str | None] = mapped_column(Text)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())
    author = relationship("User", foreign_keys=[author_id])
