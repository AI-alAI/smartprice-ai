from typing import List
from datetime import datetime, timedelta
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, func, and_
from app.schemas.admin import UserStats, ProductStats, SystemStats, UserUpdateAdmin
from app.repositories.user_repository import UserRepository
from app.repositories.product_repository import ProductRepository
from app.repositories.store_repository import StoreRepository
from app.repositories.favorite_repository import FavoriteRepository
from app.repositories.alert_repository import AlertRepository
from app.models.user import User
from app.models.product import Product
from app.models.favorite import Favorite
from app.models.alert import Alert


class AdminService:
    def __init__(self, db: AsyncSession):
        self.db = db
        self.user_repo = UserRepository(db)
        self.product_repo = ProductRepository(db)
        self.store_repo = StoreRepository(db)
        self.favorite_repo = FavoriteRepository(db)
        self.alert_repo = AlertRepository(db)

    async def get_system_stats(self) -> SystemStats:
        """Get comprehensive system statistics."""
        # User stats
        total_users = await self.user_repo.count()
        
        active_users_result = await self.db.execute(
            select(func.count()).select_from(User).where(User.is_active == True)
        )
        active_users = active_users_result.scalar()
        
        admin_users_result = await self.db.execute(
            select(func.count()).select_from(User).where(User.is_admin == True)
        )
        admin_users = admin_users_result.scalar()
        
        one_month_ago = datetime.utcnow() - timedelta(days=30)
        new_users_result = await self.db.execute(
            select(func.count()).select_from(User).where(User.created_at >= one_month_ago)
        )
        new_users_this_month = new_users_result.scalar()
        
        user_stats = UserStats(
            total_users=total_users,
            active_users=active_users,
            admin_users=admin_users,
            new_users_this_month=new_users_this_month
        )
        
        # Product stats
        total_products_result = await self.db.execute(
            select(func.count()).select_from(Product)
        )
        total_products = total_products_result.scalar()
        
        available_products_result = await self.db.execute(
            select(func.count()).select_from(Product).where(Product.is_available == True)
        )
        available_products = available_products_result.scalar()
        
        # Products by store
        products_by_store_result = await self.db.execute(
            select(Store.name, func.count(Product.id))
            .join(Product, Store.id == Product.store_id)
            .group_by(Store.name)
        )
        products_by_store = {row[0]: row[1] for row in products_by_store_result.all()}
        
        product_stats = ProductStats(
            total_products=total_products,
            available_products=available_products,
            products_by_store=products_by_store
        )
        
        # Favorites and alerts
        total_favorites_result = await self.db.execute(
            select(func.count()).select_from(Favorite)
        )
        total_favorites = total_favorites_result.scalar()
        
        total_alerts_result = await self.db.execute(
            select(func.count()).select_from(Alert)
        )
        total_alerts = total_alerts_result.scalar()
        
        return SystemStats(
            user_stats=user_stats,
            product_stats=product_stats,
            total_favorites=total_favorites,
            total_alerts=total_alerts
        )

    async def get_all_users(self, skip: int = 0, limit: int = 100) -> List[User]:
        """Get all users with pagination."""
        return await self.user_repo.get_all(skip=skip, limit=limit)

    async def update_user(self, user_id: int, user_update: UserUpdateAdmin) -> User:
        """Update user status (admin only)."""
        user = await self.user_repo.get_by_id(user_id)
        if not user:
            raise ValueError("User not found")
        
        if user_update.is_active is not None:
            user.is_active = user_update.is_active
        
        if user_update.is_admin is not None:
            user.is_admin = user_update.is_admin
        
        await self.db.flush()
        await self.db.refresh(user)
        return user

    async def delete_product(self, product_id: int) -> bool:
        """Delete a product (admin only)."""
        product = await self.product_repo.get_by_id(product_id)
        if not product:
            raise ValueError("Product not found")
        
        result = await self.product_repo.delete(product_id)
        return result is not None

    async def get_all_products(self, skip: int = 0, limit: int = 100) -> List[Product]:
        """Get all products with pagination."""
        return await self.product_repo.get_all(skip=skip, limit=limit)
