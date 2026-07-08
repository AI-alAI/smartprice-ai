from pydantic import BaseModel, Field
from datetime import datetime
from typing import Optional, List


class ProductBase(BaseModel):
    title: str
    brand: Optional[str] = None
    category: Optional[str] = None
    image: Optional[str] = None
    description: Optional[str] = None
    current_price: float
    currency: str = "USD"
    rating: float = 0.0
    store_id: int
    product_url: str


class ProductCreate(ProductBase):
    pass


class ProductUpdate(BaseModel):
    title: Optional[str] = None
    brand: Optional[str] = None
    category: Optional[str] = None
    image: Optional[str] = None
    description: Optional[str] = None
    current_price: Optional[float] = None
    currency: Optional[str] = None
    rating: Optional[float] = None
    is_available: Optional[bool] = None


class ProductResponse(BaseModel):
    id: int
    title: str
    brand: Optional[str]
    category: Optional[str]
    image: Optional[str]
    description: Optional[str]
    current_price: float
    currency: str
    rating: float
    store: str
    product_url: str
    is_available: bool
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True


class ProductSearch(BaseModel):
    query: Optional[str] = None
    brand: Optional[str] = None
    category: Optional[str] = None
    store: Optional[str] = None
    sort_by: Optional[str] = Field(None, pattern="^(price_asc|price_desc|rating_desc|created_desc)$")
    page: int = Field(1, ge=1)
    limit: int = Field(20, ge=1, le=100)


class ProductSearchResponse(BaseModel):
    products: List[ProductResponse]
    total: int
    page: int
    limit: int
    pages: int


class StoreResponse(BaseModel):
    id: int
    name: str
    url: str
    is_active: bool
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True


class ScraperRunRequest(BaseModel):
    query: str = Field(..., min_length=1)
    store: Optional[str] = None
    max_results: int = Field(20, ge=1, le=100)


class ScraperRunResponse(BaseModel):
    message: str
    products_scraped: int
    store: str
