from typing import List, Optional
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, and_, or_, func
from sqlalchemy.orm import selectinload
from app.models.product import Product
from app.models.store import Store
from app.schemas.product import ProductCreate, ProductUpdate
from app.repositories.base import BaseRepository


class ProductRepository(BaseRepository[Product, ProductCreate, ProductUpdate]):
    def __init__(self, db: AsyncSession):
        super().__init__(Product, db)

    async def search(
        self,
        query: Optional[str] = None,
        brand: Optional[str] = None,
        category: Optional[str] = None,
        store: Optional[str] = None,
        sort_by: Optional[str] = None,
        skip: int = 0,
        limit: int = 20
    ) -> tuple[List[Product], int]:
        """Search products with filters and sorting."""
        # Build query with joins
        stmt = select(Product).options(selectinload(Product.store))
        
        # Build filters
        conditions = []
        
        if query:
            conditions.append(Product.title.ilike(f"%{query}%"))
        
        if brand:
            conditions.append(Product.brand.ilike(f"%{brand}%"))
        
        if category:
            conditions.append(Product.category.ilike(f"%{category}%"))
        
        if store:
            stmt = stmt.join(Store)
            conditions.append(Store.name.ilike(f"%{store}%"))
        
        if conditions:
            stmt = stmt.where(and_(*conditions))
        
        # Only show available products
        stmt = stmt.where(Product.is_available == True)
        
        # Get total count
        count_stmt = select(func.count()).select_from(stmt.subquery())
        total_result = await self.db.execute(count_stmt)
        total = total_result.scalar()
        
        # Apply sorting
        if sort_by == "price_asc":
            stmt = stmt.order_by(Product.current_price.asc())
        elif sort_by == "price_desc":
            stmt = stmt.order_by(Product.current_price.desc())
        elif sort_by == "rating_desc":
            stmt = stmt.order_by(Product.rating.desc())
        elif sort_by == "created_desc":
            stmt = stmt.order_by(Product.created_at.desc())
        else:
            stmt = stmt.order_by(Product.created_at.desc())
        
        # Apply pagination
        stmt = stmt.offset(skip).limit(limit)
        
        result = await self.db.execute(stmt)
        products = result.scalars().all()
        
        return list(products), total

    async def get_by_url(self, product_url: str) -> Optional[Product]:
        """Get a product by its URL."""
        result = await self.db.execute(
            select(Product).where(Product.product_url == product_url)
        )
        return result.scalar_one_or_none()

    async def update_or_create_by_url(self, product_data: dict) -> Product:
        """Update existing product or create new one based on URL."""
        existing = await self.get_by_url(product_data["product_url"])
        
        if existing:
            # Update existing product
            for field, value in product_data.items():
                if hasattr(existing, field):
                    setattr(existing, field, value)
            await self.db.flush()
            await self.db.refresh(existing)
            return existing
        else:
            # Create new product
            # Get store by name
            store_result = await self.db.execute(
                select(Store).where(Store.name == product_data["store"])
            )
            store = store_result.scalar_one_or_none()
            
            if not store:
                raise ValueError(f"Store '{product_data['store']}' not found")
            
            product_data["store_id"] = store.id
            product_data.pop("store")
            
            db_obj = Product(**product_data)
            self.db.add(db_obj)
            await self.db.flush()
            await self.db.refresh(db_obj)
            return db_obj
