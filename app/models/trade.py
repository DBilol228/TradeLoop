from datetime import datetime
from sqlalchemy import (
    Boolean,
    CheckConstraint,
    DateTime,
    ForeignKey,
    String,
    Text,
    UniqueConstraint,
    func
)
from sqlalchemy.orm import Mapped, mapped_column, relationship
from app.database.base import Base

class Trade(Base):
    __tablename__ = "trades"
    __table_args__ = (
        CheckConstraint("sender_id != receiver_id"),
        CheckConstraint("offered_listing_id != requested_listing_id"),
        CheckConstraint(
            "status IN "
            "('pending', 'accepted', 'rejected', 'cancelled', 'completed')"
        ),
    )
    id: Mapped[int] = mapped_column(primary_key=True)
    sender_id: Mapped[int] = mapped_column(ForeignKey("users.id"),index=True)
    receiver_id: Mapped[int] = mapped_column(ForeignKey("users.id"),index=True)
    offered_listing_id: Mapped[int] = mapped_column(ForeignKey("listings.id"),index=True)
    requested_listing_id: Mapped[int] = mapped_column(ForeignKey("listings.id"),index=True)
    comment: Mapped[str | None] = mapped_column(Text)
    status: Mapped[str] = mapped_column(String(20),default="pending",index=True)
    sender_confirmed: Mapped[bool] = mapped_column(Boolean,default=False)
    receiver_confirmed: Mapped[bool] = mapped_column(Boolean,default=False)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True),server_default=func.now())
    completed_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True))
    sender = relationship("User", foreign_keys=[sender_id])
    receiver = relationship("User", foreign_keys=[receiver_id])
    offered_listing = relationship("Listing",foreign_keys=[offered_listing_id])
    requested_listing = relationship("Listing",foreign_keys=[requested_listing_id])
    items = relationship("TradeItem", cascade="all, delete-orphan", lazy="selectin", order_by="TradeItem.id")

    @property
    def offered_listing_ids(self):
        return [item.listing_id for item in self.items if item.side == "offered"] or [self.offered_listing_id]

    @property
    def requested_listing_ids(self):
        return [item.listing_id for item in self.items if item.side == "requested"] or [self.requested_listing_id]


class TradeItem(Base):
    __tablename__ = "trade_items"
    __table_args__ = (
        CheckConstraint("side IN ('offered', 'requested')"),
        UniqueConstraint("trade_id", "listing_id"),
    )
    id: Mapped[int] = mapped_column(primary_key=True)
    trade_id: Mapped[int] = mapped_column(ForeignKey("trades.id", ondelete="CASCADE"), index=True)
    listing_id: Mapped[int] = mapped_column(ForeignKey("listings.id"), index=True)
    side: Mapped[str] = mapped_column(String(10))
