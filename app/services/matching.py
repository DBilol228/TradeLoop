from decimal import Decimal
from fastapi import HTTPException
from sqlalchemy import select
from sqlalchemy.orm import selectinload
from app.models.listing import Listing
from app.services.listing_access import public_listing_conditions

def matches_preferences(preferences, listing):
    if not preferences:
        return True
    return any(
        preference.category_id == listing.category_id
        and (
            preference.subcategory_id is None
            or preference.subcategory_id == listing.subcategory_id
        )
        for preference in preferences
    )

def matches_condition(preferences, listing):
    if not preferences:
        return True
    return any(
        preference.category_id == listing.category_id
        and (
            preference.subcategory_id is None
            or preference.subcategory_id == listing.subcategory_id
        )
        and (
            preference.condition is None
            or preference.condition == listing.condition
        )
        for preference in preferences
    )

def find_matches(db, listing_id, current_user, limit):
    listing = db.get(Listing, listing_id)
    if listing is None:
        raise HTTPException(status_code=404, detail="Listing not found")
    if listing.owner_id != current_user.id:
        raise HTTPException(status_code=403, detail="Choose your own listing")
    if listing.status != "available":
        raise HTTPException(status_code=409, detail="Listing must be available")
    candidates = db.scalars(
        select(Listing).where(
            Listing.owner_id != current_user.id,
            *public_listing_conditions()
        ).options(
            selectinload(Listing.preferences),
            selectinload(Listing.images)
        )
    ).all()
    results = []
    for candidate in candidates:
        if not matches_preferences(listing.preferences, candidate):
            continue
        if not matches_preferences(candidate.preferences, listing):
            continue
        score = 55
        reasons = [
            "Matches your exchange preferences",
            "Your listing matches the other user's preferences"
        ]
        difference = abs(
            listing.estimated_value - candidate.estimated_value
        )
        highest_value = max(
            listing.estimated_value,
            candidate.estimated_value
        )
        if highest_value == 0:
            value_points = 20
        else:
            value_points = int(
                (
                    (Decimal("1") - difference / highest_value)
                    * Decimal("20")
                ).quantize(Decimal("1"))
            )
        score += value_points
        if value_points > 0:
            reasons.append(f"Value similarity: {value_points}/20")
        if listing.city.strip().casefold() == candidate.city.strip().casefold():
            score += 15
            reasons.append("Same city")
        if (
            matches_condition(listing.preferences, candidate)
            and matches_condition(candidate.preferences, listing)
        ):
            score += 10
            reasons.append("Condition requirements satisfied")
        results.append({
            "listing": candidate,
            "score": score,
            "reasons": reasons,
            "value_difference": difference
        })
    results.sort(
        key=lambda item: (
            -item["score"],
            item["value_difference"],
            -item["listing"].id
        )
    )
    return results[:limit]
