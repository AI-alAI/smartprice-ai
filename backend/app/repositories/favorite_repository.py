from typing import List, Optional
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, and_
from sqlalchemy.orm import selectinload
from app.models.favorite import Favorite
from app.schemas.favorite import FavoriteCreate


class FavoriteRepository:
    def __init__(self, db: AsyncSession):
        self.db = db

    async def get_user_favorites(self, user_id: int) -> List[Favorite]:
        """Get all favorites for a user."""
        result = await self.db.execute(
            select(Favorite)
            .options(selectinload(Favorite.product).selectinload(Favorite.product.store))
            .where(Favorite.user_id == user_id)
            .order_by(Favorite.created_at.desc())
        )
        return result.scalars().all()

    async def get_by_user_and_product(self, user_id: int, product_id: int) -> Optional[Favorite]:
        """Get a favorite by user and product."""
        result = await self.db.execute(
            select(Favorite)
            .where(and_(Favorite.user_id == user_id, Favorite.product_id == product_id))
        )
        return result.scalar_one_or_none()

    async def create(self, user_id: int, favorite_in: FavoriteCreate) -> Favorite:
        """Create a new favorite."""
        favorite = Favorite(user_id=user_id, product_id=favorite_in.product_id)
        self.db.add(favorite)
        await self.db.flush()
        await self.db.refresh(favorite)
        return favorite

    async def delete(self, favorite_id: int) -> bool:
        """Delete a favorite by ID."""
        result = await self.db.execute(
            select(Favorite).where(Favorite.id == favorite_id)
        )
        favorite = result.scalar_one_or_none()
        
        if favorite:
            await self.db.delete(favorite)
            await self.db.flush()
            return True
        return False
