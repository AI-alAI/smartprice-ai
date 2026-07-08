from pydantic import BaseModel
from typing import List, Optional
from datetime import datetime


class UserStats(BaseModel):
    total_users: int
    active_users: int
    admin_users: int
    new_users_this_month: int


class ProductStats(BaseModel):
    total_products: int
    available_products: int
    products_by_store: dict[str, int]


class SystemStats(BaseModel):
    user_stats: UserStats
    product_stats: ProductStats
    total_favorites: int
    total_alerts: int


class UserUpdateAdmin(BaseModel):
    is_active: Optional[bool] = None
    is_admin: Optional[bool] = None


class ScrapingJob(BaseModel):
    id: str
    store: str
    query: str
    status: str
    products_scraped: int
    started_at: datetime
    completed_at: Optional[datetime] = None
    error: Optional[str] = None
