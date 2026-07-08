from pydantic import BaseModel
from datetime import datetime
from typing import Optional


class FavoriteBase(BaseModel):
    product_id: int


class FavoriteCreate(FavoriteBase):
    pass


class FavoriteResponse(BaseModel):
    id: int
    user_id: int
    product_id: int
    product: dict
    created_at: datetime

    class Config:
        from_attributes = True


class AlertBase(BaseModel):
    product_id: int
    target_price: float


class AlertCreate(AlertBase):
    pass


class AlertUpdate(BaseModel):
    target_price: Optional[float] = None
    is_active: Optional[bool] = None


class AlertResponse(BaseModel):
    id: int
    user_id: int
    product_id: int
    product: dict
    target_price: float
    is_active: bool
    is_triggered: bool
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True
