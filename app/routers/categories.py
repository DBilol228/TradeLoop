from fastapi import APIRouter, Depends, HTTPException, Response
from sqlalchemy import select
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session
from app.core.security import require_admin
from app.database.database import get_db
from app.models.category import Category, Subcategory
from app.models.user import User
from app.schemas.category import *

router = APIRouter(tags=["Categories"])

@router.get("/categories", response_model=list[CategoryResponse])
def get_categoriies(db: Session = Depends(get_db)):
    return db.scalars(
        select(Category).order_by(Category.id)
    ).all()

@router.post("/categories", response_model=CategoryResponse, status_code=201)
def create_category(
    data: CategoryCreate,
    db: Session = Depends(get_db),
    admin: User = Depends(require_admin)
):
    category = Category(**data.model_dump())
    db.add(category)
    try:
        db.commit()
    except IntegrityError:
        db.rollback()
        raise HTTPException(status_code=409, detail="Category name or slug already exists")
    db.refresh(category)
    return category

@router.get("/subcategories", response_model=list[SubcategoryResponse])
def get_subcategories(
    category_id: int | None = None,
    db: Session = Depends(get_db)
):
    query = select(Subcategory).order_by(Subcategory.id)
    if category_id is not None:
        query = query.where(Subcategory.category_id == category_id)
    return db.scalars(query).all()

@router.post("/subcategories", response_model=SubcategoryResponse, status_code=201)
def create_subcategory(
    data: SubcategoryCreate,
    db: Session = Depends(get_db),
    admin: User = Depends(require_admin)
):
    category = db.get(Category, data.category_id)
    if category is None:
        raise HTTPException(status_code=404, detail="Category not found")
    subcategory = Subcategory(**data.model_dump())
    db.add(subcategory)
    try:
        db.commit()
    except IntegrityError:
        db.rollback()
        raise HTTPException(
            status_code=409,
            detail="Subcategory already exists or category is unavailable"
        )
    db.refresh(subcategory)
    return subcategory

@router.patch("/categories/{category_id}", response_model=CategoryResponse)
def update_category(
    category_id: int,
    data: CategoryUpdate,
    db: Session = Depends(get_db),
    admin: User = Depends(require_admin)
):
    category = db.scalar(
        select(Category).where(Category.id == category_id).with_for_update()
    )
    if category is None:
        raise HTTPException(status_code=404, detail="Category not found")

    category.name = data.name

    try:
        db.commit()
    except IntegrityError:
        db.rollback()
        raise HTTPException(
            status_code=409,
            detail="Category name already exists"
        )

    db.refresh(category)
    return category

@router.delete("/categories/{category_id}", status_code=204)
def delete_category(
    category_id: int,
    db: Session = Depends(get_db),
    admin: User = Depends(require_admin)
):
    category = db.scalar(
        select(Category).where(Category.id == category_id).with_for_update()
    )
    if category is None:
        raise HTTPException(status_code=404, detail="Category not found")

    subcategory_id = db.scalar(
        select(Subcategory.id).where(
            Subcategory.category_id == category_id
        ).limit(1)
    )
    if subcategory_id is not None:
        raise HTTPException(
            status_code=409,
            detail="Remove unused subcategories first"
        )

    db.delete(category)

    try:
        db.commit()
    except IntegrityError:
        db.rollback()
        raise HTTPException(
            status_code=409,
            detail="Category is used by listings or exchange preferences"
        )
    return Response(status_code=204)

@router.patch("/subcategories/{subcategory_id}", response_model=SubcategoryResponse)
def update_subcategory(
    subcategory_id: int,
    data: SubcategoryUpdate,
    db: Session = Depends(get_db),
    admin: User = Depends(require_admin)
):
    subcategory = db.scalar(
        select(Subcategory).where(
            Subcategory.id == subcategory_id
        ).with_for_update()
    )
    if subcategory is None:
        raise HTTPException(status_code=404, detail="Subcategory not found")
    subcategory.name = data.name
    try:
        db.commit()
    except IntegrityError:
        db.rollback()
        raise HTTPException(
            status_code=409,
            detail="Subcategory name already exists in this category"
        )
    db.refresh(subcategory)
    return subcategory

@router.delete("/subcategories/{subcategory_id}", status_code=204)
def delete_subcategory(
    subcategory_id: int,
    db: Session = Depends(get_db),
    admin: User = Depends(require_admin)
):
    subcategory = db.scalar(
        select(Subcategory).where(
            Subcategory.id == subcategory_id
        ).with_for_update()
    )
    if subcategory is None:
        raise HTTPException(status_code=404, detail="Subcategory not found")

    db.delete(subcategory)
    try:
        db.commit()
    except IntegrityError:
        db.rollback()
        raise HTTPException(
            status_code=409,
            detail="Subcategory is used by listings or exchange preferences"
        )
    return Response(status_code=204)