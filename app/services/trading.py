from fastapi import HTTPException
from sqlalchemy import select
from app.models.listing import Listing
from app.models.trade import Trade, TradeItem
from app.models.user import User
from app.models.dispute import Dispute
from app.services.listing_access import visible_listing
from app.services.notifications import create_notification
from datetime import datetime, timezone
from decimal import Decimal

def create_trade(db, data, current_user):
    listings = db.scalars(
        select(Listing).where(
            Listing.id.in_(data.offered_listing_ids + data.requested_listing_ids)
        ).order_by(Listing.id).with_for_update()
        .execution_options(populate_existing=True)
    ).all()
    by_id = {listing.id: listing for listing in listings}
    if len(by_id) != len(data.offered_listing_ids) + len(data.requested_listing_ids):
        raise HTTPException(404, detail="Listing not found")
    offered = by_id.get(data.offered_listing_id)
    requested = by_id.get(data.requested_listing_id)
    if offered is None or requested is None:
        raise HTTPException(status_code=404, detail="Listing not found")
    if any(by_id[i].owner_id != current_user.id for i in data.offered_listing_ids):
        raise HTTPException(status_code=403, detail="Offer your own listing")
    if requested.owner_id == current_user.id:
        raise HTTPException(status_code=400, detail="Cannot trade with yourself")
    if any(by_id[i].owner_id != requested.owner_id for i in data.requested_listing_ids):
        raise HTTPException(400, detail="Requested listings must belong to one recipient")
    if any(item.status != "available" for item in listings):
        raise HTTPException(status_code=409, detail="Listings must be available")
    receiver = db.get(User, requested.owner_id)
    if receiver is None or not receiver.is_active:
        raise HTTPException(status_code=409, detail="Recipient is unavailable")
    trade = Trade(
        sender_id=current_user.id,
        receiver_id=requested.owner_id,
        offered_listing_id=offered.id,
        requested_listing_id=requested.id,
        comment=data.comment,
        items=[TradeItem(listing_id=i, side=side) for side, ids in
               (("offered", data.offered_listing_ids), ("requested", data.requested_listing_ids)) for i in ids]
    )
    db.add(trade)
    db.flush()
    create_notification(
        db,
        user_id=trade.receiver_id,
        event_type="trade_created",
        message="You received a new trade offer",
        trade_id=trade.id
    )
    return trade

def lock_trade_listings(db, trade):
    ids = trade.offered_listing_ids + trade.requested_listing_ids
    listings = db.scalars(
        select(Listing).where(
            Listing.id.in_(ids)
        ).order_by(Listing.id).with_for_update()
        .execution_options(populate_existing=True)
    ).all()
    if len(listings) != len(ids):
        raise HTTPException(status_code=409, detail="Trade listings unavailable")
    return listings

def process_trade(db, trade_id, current_user, action):
    trade = db.scalar(
        select(Trade).where(Trade.id == trade_id).with_for_update()
        .execution_options(populate_existing=True)
    )
    if trade is None:
        raise HTTPException(status_code=404, detail="Trade not found")
    if current_user.id not in (trade.sender_id, trade.receiver_id):
        raise HTTPException(status_code=403, detail="You are not a participant")
    if action in ("accept", "reject"):
        if current_user.id != trade.receiver_id:
            raise HTTPException(
                status_code=403,
                detail="Only the recipient can accept or reject"
            )
    if action == "cancel" and current_user.id != trade.sender_id:
        raise HTTPException(
            status_code=403,
            detail="Only the sender can cancel"
        )
    if action in ("accept", "reject", "cancel"):
        if trade.status != "pending":
            raise HTTPException(
                status_code=409,
                detail="Trade must be pending"
            )
        if action == "accept":
            listings = lock_trade_listings(db, trade)
            owners = {item.id: item.owner_id for item in listings}
            if (any(owners[i] != trade.sender_id for i in trade.offered_listing_ids)
                    or any(owners[i] != trade.receiver_id for i in trade.requested_listing_ids)
                    or any(not db.get(User, uid).is_active for uid in (trade.sender_id, trade.receiver_id))):
                raise HTTPException(409, detail="Trade participants unavailable")
            if any(listing.status != "available" for listing in listings):
                raise HTTPException(
                    status_code=409,
                    detail="One of the listings is no longer available"
                )
            for listing in listings:
                listing.status = "reserved"
            trade.status = "accepted"
            recipient_id = trade.sender_id
            event = "trade_accepted"
            message = "Your trade offer was accepted"
        elif action == "reject":
            trade.status = "rejected"
            recipient_id = trade.sender_id
            event = "trade_rejected"
            message = "Your trade offer was rejected"
        else:
            trade.status = "cancelled"
            recipient_id = trade.receiver_id
            event = "trade_cancelled"
            message = "A trade offer was cancelled"
        create_notification(
            db,
            user_id=recipient_id,
            event_type=event,
            message=message,
            trade_id=trade.id
        )
    elif action == "confirm":
        if db.scalar(select(Dispute.id).where(Dispute.trade_id == trade.id, Dispute.status == "open")) is not None:
            raise HTTPException(status_code=409, detail="Resolve the open dispute before confirming")
        if trade.status == "completed":
            return trade
        if trade.status != "accepted":
            raise HTTPException(
                status_code=409,
                detail="Only accepted trades can be confirmed"
            )
        listings = lock_trade_listings(db, trade)
        if any(listing.status != "reserved" for listing in listings):
            raise HTTPException(
                status_code=409,
                detail="Trade listings must be reserved"
            )
        if current_user.id == trade.sender_id:
            if trade.sender_confirmed:
                return trade
            trade.sender_confirmed = True
            recipient_id = trade.receiver_id
        else:
            if trade.receiver_confirmed:
                return trade
            trade.receiver_confirmed = True
            recipient_id = trade.sender_id
        if trade.sender_confirmed and trade.receiver_confirmed:
            trade.status = "completed"
            trade.completed_at = datetime.now(timezone.utc)
            for listing in listings:
                listing.status = "traded"
            for user_id in (trade.sender_id, trade.receiver_id):
                create_notification(
                    db,
                    user_id=user_id,
                    event_type="trade_completed",
                    message="Your trade was completed",
                    trade_id=trade.id
                )
        else:
            create_notification(
                db,
                user_id=recipient_id,
                event_type="trade_confirmed",
                message="The other participant confirmed the exchange",
                trade_id=trade.id
            )
    else:
        raise HTTPException(status_code=400, detail="Unknown trade action")
    return trade

def compare_values(db, first_listing_id, second_listing_id, viewer=None):
    if first_listing_id == second_listing_id:
        raise HTTPException(
            status_code=400,
            detail="Choose two different listings"
        )
    first = visible_listing(db, first_listing_id, viewer)
    second = visible_listing(db, second_listing_id, viewer)
    first_value = first.estimated_value
    second_value = second.estimated_value
    difference = abs(first_value - second_value)
    highest_value = max(first_value, second_value)
    if highest_value == 0:
        percentage = Decimal("0")
    else:
        percentage = difference / highest_value * Decimal("100")
    closeness = int(
        (Decimal("100") - percentage).quantize(Decimal("1"))
    )
    return {
        "offered_value": first_value,
        "requested_value": second_value,
        "value_difference": difference,
        "percentage_difference": percentage.quantize(Decimal("0.01")),
        "closeness_score": closeness,
        "currency": "USD"
    }
