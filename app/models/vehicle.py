from decimal import Decimal
from sqlalchemy import CheckConstraint, ForeignKey, Numeric, String
from sqlalchemy.orm import Mapped, mapped_column
from app.database.base import Base

class VehicleDetail(Base):
    __tablename__ = "vehicle_details"
    __table_args__ = (
        CheckConstraint("year IS NULL OR year >= 1800"),
        CheckConstraint("mileage IS NULL OR mileage >= 0"),
        CheckConstraint("engine_volume IS NULL OR engine_volume > 0")
    )
    listing_id: Mapped[int] = mapped_column(ForeignKey("listings.id", ondelete="CASCADE"),primary_key=True)
    brand: Mapped[str | None] = mapped_column(String(100))
    model: Mapped[str | None] = mapped_column(String(100))
    year: Mapped[int | None]
    mileage: Mapped[int | None]
    color: Mapped[str | None] = mapped_column(String(50))
    fuel_type: Mapped[str | None] = mapped_column(String(50))
    transmission: Mapped[str | None] = mapped_column(String(50))
    engine_volume: Mapped[Decimal | None] = mapped_column(Numeric(5, 2))