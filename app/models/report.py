from datetime import datetime
from sqlalchemy import ForeignKey, String, Text, DateTime, UniqueConstraint, CheckConstraint, func
from sqlalchemy.orm import Mapped, mapped_column
from app.database.base import Base

class Report(Base):
    __tablename__ = 'reports'
    __table_args__ = (UniqueConstraint('listing_id','reporter_id',name='uq_report_listing_reporter'), CheckConstraint("status IN ('pending','resolved','dismissed')",name='report_status'))
    id: Mapped[int] = mapped_column(primary_key=True)
    listing_id: Mapped[int | None] = mapped_column(ForeignKey('listings.id',ondelete='SET NULL'))
    reporter_id: Mapped[int] = mapped_column(ForeignKey('users.id'))
    listing_title: Mapped[str] = mapped_column(String(150))
    reason: Mapped[str] = mapped_column(Text)
    status: Mapped[str] = mapped_column(String(20),default='pending',index=True)
    response: Mapped[str | None] = mapped_column(Text)
    reviewed_by: Mapped[int | None] = mapped_column(ForeignKey('users.id'))
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True),server_default=func.now())
    reviewed_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True))
