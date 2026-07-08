from typing import Optional
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from app.models.store import Store
from app.schemas.product import StoreResponse


class StoreRepository:
    def __init__(self, db: AsyncSession):
        self.db = db

    async def get_all(self) -> list[Store]:
        """Get all stores."""
        result = await self.db.execute(select(Store))
        return result.scalars().all()

    async def get_by_name(self, name: str) -> Optional[Store]:
        """Get a store by name."""
        result = await self.db.execute(
            select(Store).where(Store.name.ilike(name))
        )
        return result.scalar_one_or_none()

    async def get_by_id(self, id: int) -> Optional[Store]:
        """Get a store by ID."""
        result = await self.db.execute(
            select(Store).where(Store.id == id)
        )
        return result.scalar_one_or_none()

    async def create(self, name: str, url: str) -> Store:
        """Create a new store."""
        store = Store(name=name, url=url)
        self.db.add(store)
        await self.db.flush()
        await self.db.refresh(store)
        return store
