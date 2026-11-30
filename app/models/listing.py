from datetime import datetime
from decimal import Decimal
from sqlalchemy import (
    CheckConstraint,
    DateTime,
    ForeignKey,
    Numeric,
    String,
    Text,
    func,
    Boolean
)
from sqlalchemy.orm import Mapped, mapped_column, relationship
from app.database.base import Base

class Listing(Base):
    __tablename__ = "listings"
    __table_args__ = (
        CheckConstraint("estimated_value >= 0"),
        CheckConstraint(
            "status IN ('available', 'reserved', 'paused', 'traded')"
        )
    )
    id: Mapped[int] = mapped_column(primary_key=True)
    owner_id: Mapped[int] = mapped_column(ForeignKey("users.id"),index=True)
    category_id: Mapped[int] = mapped_column(ForeignKey("categories.id"),index=True)
    subcategory_id: Mapped[int | None] = mapped_column(ForeignKey("subcategories.id"),index=True)
    title: Mapped[str] = mapped_column(String(150))
    description: Mapped[str] = mapped_column(Text)
    estimated_value: Mapped[Decimal] = mapped_column(Numeric(14, 2))
    city: Mapped[str] = mapped_column(String(100), index=True)
    condition: Mapped[str | None] = mapped_column(String(50))
    status: Mapped[str] = mapped_column(String(20),default="available",index=True)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True),server_default=func.now())
    owner = relationship("User")
    category = relationship("Category")
    subcategory = relationship("Subcategory")
    images = relationship("ListingImage",cascade="all, delete-orphan")
    preferences = relationship("ListingPreference",cascade="all, delete-orphan")
    product = relationship("ProductDetail",uselist=False,cascade="all, delete-orphan")
    vehicle = relationship("VehicleDetail",uselist=False,cascade="all, delete-orphan")
    property_detail = relationship("PropertyDetail",uselist=False,cascade="all, delete-orphan")
    is_admin_paused: Mapped[bool] = mapped_column(Boolean,default=False,server_default="false")

class ListingImage(Base):
    __tablename__ = "listing_images"
    id: Mapped[int] = mapped_column(primary_key=True)
    listing_id: Mapped[int] = mapped_column(ForeignKey("listings.id", ondelete="CASCADE"),index=True)
    image_url: Mapped[str] = mapped_column(String(500))

class ListingPreference(Base):
    __tablename__ = "listing_preferences"
    id: Mapped[int] = mapped_column(primary_key=True)
    listing_id: Mapped[int] = mapped_column(ForeignKey("listings.id", ondelete="CASCADE"),index=True)
    category_id: Mapped[int] = mapped_column(ForeignKey("categories.id"))
    subcategory_id: Mapped[int | None] = mapped_column(ForeignKey("subcategories.id"))
    condition: Mapped[str | None] = mapped_column(String(50))