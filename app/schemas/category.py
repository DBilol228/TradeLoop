from typing import Literal
from pydantic import BaseModel, ConfigDict, Field

class CategoryCreate(BaseModel):
    name: str = Field(min_length=1, max_length=100)
    slug: Literal["products", "vehicles", "properties"]

class CategoryResponse(CategoryCreate):
    model_config = ConfigDict(from_attributes=True)
    id: int

class SubcategoryCreate(BaseModel):
    category_id: int = Field(gt=0)
    name: str = Field(min_length=1, max_length=100)

class SubcategoryResponse(SubcategoryCreate):
    model_config = ConfigDict(from_attributes=True)
    id: int

class CategoryUpdate(BaseModel):
    name: str = Field(min_length=1, max_length=100)

class SubcategoryUpdate(BaseModel):
    name: str = Field(min_length=1, max_length=100)