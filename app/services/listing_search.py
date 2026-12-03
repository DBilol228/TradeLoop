"""Literal catalogue search across the actual listing fields; not an AI search."""
from sqlalchemy import or_
from app.models.category import Category, Subcategory
from app.models.listing import Listing
from app.models.product import ProductDetail
from app.models.vehicle import VehicleDetail


def text_search(query):
    return or_(
        Listing.title.icontains(query, autoescape=True),
        Listing.description.icontains(query, autoescape=True),
        Listing.subcategory.has(Subcategory.name.icontains(query, autoescape=True)),
        Listing.category.has(Category.name.icontains(query, autoescape=True)),
        Listing.product.has(or_(ProductDetail.brand.icontains(query, autoescape=True), ProductDetail.model.icontains(query, autoescape=True))),
        Listing.vehicle.has(or_(VehicleDetail.brand.icontains(query, autoescape=True), VehicleDetail.model.icontains(query, autoescape=True))),
    )
