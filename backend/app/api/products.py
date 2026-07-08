from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession
from app.database.session import get_db
from app.schemas.product import (
    ProductResponse,
    ProductSearch,
    ProductSearchResponse,
    ScraperRunRequest,
    ScraperRunResponse,
    StoreResponse,
)
from app.services.product_service import ProductService
from app.core.deps import get_current_admin_user
from app.models.user import User

router = APIRouter(prefix="/products", tags=["Products"])


@router.get("", response_model=ProductSearchResponse)
async def search_products(
    query: str = None,
    brand: str = None,
    category: str = None,
    store: str = None,
    sort_by: str = None,
    page: int = 1,
    limit: int = 20,
    db: AsyncSession = Depends(get_db)
):
    """Search products with filtering and sorting."""
    search_params = ProductSearch(
        query=query,
        brand=brand,
        category=category,
        store=store,
        sort_by=sort_by,
        page=page,
        limit=limit
    )
    product_service = ProductService(db)
    return await product_service.search_products(search_params)


@router.get("/{product_id}", response_model=ProductResponse)
async def get_product(
    product_id: int,
    db: AsyncSession = Depends(get_db)
):
    """Get a specific product by ID."""
    product_service = ProductService(db)
    product = await product_service.get_product_by_id(product_id)
    
    if not product:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Product not found"
        )
    
    return product


@router.post("/scraper/run", response_model=ScraperRunResponse)
async def run_scraper(
    scraper_request: ScraperRunRequest,
    current_user: User = Depends(get_current_admin_user),
    db: AsyncSession = Depends(get_db)
):
    """Run a scraper to fetch products (Admin only)."""
    product_service = ProductService(db)
    return await product_service.run_scraper(scraper_request)


@router.get("/stores/all", response_model=list[StoreResponse])
async def get_stores(
    db: AsyncSession = Depends(get_db)
):
    """Get all available stores."""
    product_service = ProductService(db)
    return await product_service.get_all_stores()
