from pydantic import BaseModel, Field

class UserStatusUpdate(BaseModel):
    is_active: bool

class CategoryStatisticsResponse(BaseModel):
    category_id: int
    name: str
    slug: str
    listings_count: int = Field(ge=0)

class AdminStatisticsResponse(BaseModel):
    users_count: int = Field(ge=0)
    listings_count: int = Field(ge=0)
    products_count: int = Field(ge=0)
    vehicles_count: int = Field(ge=0)
    properties_count: int = Field(ge=0)
    active_trades_count: int = Field(ge=0)
    completed_trades_count: int = Field(ge=0)
    popular_categories: list[CategoryStatisticsResponse] = Field(default_factory=list)
