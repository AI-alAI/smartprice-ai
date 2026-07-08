from typing import List, Optional
from sqlalchemy.ext.asyncio import AsyncSession
from app.schemas.product import ProductSearch, ProductSearchResponse, ScraperRunRequest, ScraperRunResponse
from app.repositories.product_repository import ProductRepository
from app.repositories.store_repository import StoreRepository
from app.scrapers.scraper_factory import ScraperFactory
from app.scrapers.base import ScrapedProduct
from app.models.product import Product


class ProductService:
    def __init__(self, db: AsyncSession):
        self.db = db
        self.product_repo = ProductRepository(db)
        self.store_repo = StoreRepository(db)

    async def search_products(self, search_params: ProductSearch) -> ProductSearchResponse:
        """Search products with filters and sorting."""
        skip = (search_params.page - 1) * search_params.limit
        
        products, total = await self.product_repo.search(
            query=search_params.query,
            brand=search_params.brand,
            category=search_params.category,
            store=search_params.store,
            sort_by=search_params.sort_by,
            skip=skip,
            limit=search_params.limit
        )
        
        pages = (total + search_params.limit - 1) // search_params.limit
        
        return ProductSearchResponse(
            products=products,
            total=total,
            page=search_params.page,
            limit=search_params.limit,
            pages=pages
        )

    async def get_product_by_id(self, product_id: int) -> Optional[Product]:
        """Get a product by ID."""
        return await self.product_repo.get_by_id(product_id)

    async def run_scraper(self, scraper_request: ScraperRunRequest) -> ScraperRunResponse:
        """Run a scraper to fetch products from a store."""
        # Determine which scraper to use
        if scraper_request.store:
            scraper = ScraperFactory.create_scraper(scraper_request.store)
            store_name = scraper.store_name
        else:
            # Default to Amazon if no store specified
            scraper = ScraperFactory.create_scraper("amazon")
            store_name = scraper.store_name
        
        # Ensure store exists in database
        store = await self.store_repo.get_by_name(store_name)
        if not store:
            # Create store if it doesn't exist
            store = await self.store_repo.create(
                name=store_name,
                url=scraper.base_url
            )
        
        # Run scraper
        scraped_products = await scraper.search_products(
            query=scraper_request.query,
            max_results=scraper_request.max_results
        )
        
        # Save products to database
        products_saved = 0
        for scraped_product in scraped_products:
            try:
                product_data = {
                    "title": scraped_product.title,
                    "brand": scraped_product.brand,
                    "category": scraped_product.category,
                    "image": scraped_product.image,
                    "description": scraped_product.description,
                    "current_price": scraped_product.current_price,
                    "currency": scraped_product.currency,
                    "rating": scraped_product.rating,
                    "product_url": scraped_product.product_url,
                    "store": store_name,
                    "is_available": True
                }
                
                await self.product_repo.update_or_create_by_url(product_data)
                products_saved += 1
            except Exception as e:
                print(f"Error saving product: {e}")
                continue
        
        return ScraperRunResponse(
            message=f"Successfully scraped {products_saved} products from {store_name}",
            products_scraped=products_saved,
            store=store_name
        )

    async def get_all_stores(self) -> List:
        """Get all available stores."""
        return await self.store_repo.get_all()
