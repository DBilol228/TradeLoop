"""One visibility policy for public catalogues and direct listing links."""
from fastapi import HTTPException
from sqlalchemy import and_, or_, select
from app.models.dispute import Dispute
from app.models.listing import Listing
from app.models.trade import Trade, TradeItem
from app.models.user import User


def public_listing_conditions():
    return Listing.status == "available", Listing.owner.has(User.is_active.is_(True))


def visible_listing(db, listing_id, user=None):
    listing = db.get(Listing, listing_id)
    if listing is None:
        raise HTTPException(404, detail="Listing not found")
    if user is not None and (user.role == "admin" or user.id == listing.owner_id):
        return listing
    active_owner = db.scalar(select(User.is_active).where(User.id == listing.owner_id))
    if listing.status == "available" and active_owner:
        return listing
    # Private history remains usable after reservation, completion or admin cancellation.
    if user is not None:
        history = db.scalar(select(Trade.id).where(
            or_(Trade.offered_listing_id == listing.id, Trade.requested_listing_id == listing.id,
                Trade.items.any(TradeItem.listing_id == listing.id)),
            or_(Trade.sender_id == user.id, Trade.receiver_id == user.id),
            or_(Trade.status.in_(["accepted", "completed"]), and_(
                Trade.status == "cancelled",
                Trade.id.in_(select(Dispute.trade_id).where(Dispute.status == "cancelled"))
            ))
        ).limit(1))
        if history is not None:
            return listing
    raise HTTPException(404, detail="Listing not found")
