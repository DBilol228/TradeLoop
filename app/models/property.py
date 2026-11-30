from decimal import Decimal
from sqlalchemy import CheckConstraint, ForeignKey, Numeric, String
from sqlalchemy.orm import Mapped, mapped_column
from app.database.base import Base

class PropertyDetail(Base):
    __tablename__ = "property_details"
    __table_args__ = (
        CheckConstraint("area > 0"),
        CheckConstraint("rooms IS NULL OR rooms >= 0"),
        CheckConstraint("bathrooms IS NULL OR bathrooms >= 0"),
        CheckConstraint("total_floors IS NULL OR total_floors > 0"),
        CheckConstraint(
            "floor IS NULL OR total_floors IS NULL "
            "OR floor <= total_floors"
        )
    )
    listing_id: Mapped[int] = mapped_column(ForeignKey("listings.id", ondelete="CASCADE"),primary_key=True)
    area: Mapped[Decimal] = mapped_column(Numeric(12, 2))
    rooms: Mapped[int | None]
    bathrooms: Mapped[int | None]
    floor: Mapped[int | None]
    total_floors: Mapped[int | None]
    renovation: Mapped[str | None] = mapped_column(String(100))