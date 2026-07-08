from typing import List
from sqlalchemy.ext.asyncio import AsyncSession
from fastapi import HTTPException, status
from app.schemas.favorite import FavoriteCreate, FavoriteResponse, AlertCreate, AlertUpdate, AlertResponse
from app.repositories.favorite_repository import FavoriteRepository
from app.repositories.alert_repository import AlertRepository
from app.repositories.product_repository import ProductRepository
from app.models.favorite import Favorite
from app.models.alert import Alert


class FavoriteService:
    def __init__(self, db: AsyncSession):
        self.db = db
        self.favorite_repo = FavoriteRepository(db)
        self.product_repo = ProductRepository(db)

    async def get_user_favorites(self, user_id: int) -> List[Favorite]:
        """Get all favorites for a user."""
        return await self.favorite_repo.get_user_favorites(user_id)

    async def add_favorite(self, user_id: int, favorite_in: FavoriteCreate) -> Favorite:
        """Add a product to user's favorites."""
        # Check if product exists
        product = await self.product_repo.get_by_id(favorite_in.product_id)
        if not product:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Product not found"
            )

        # Check if already favorited
        existing = await self.favorite_repo.get_by_user_and_product(
            user_id, favorite_in.product_id
        )
        if existing:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Product already in favorites"
            )

        return await self.favorite_repo.create(user_id, favorite_in)

    async def remove_favorite(self, favorite_id: int, user_id: int) -> bool:
        """Remove a product from user's favorites."""
        favorite = await self.favorite_repo.get_by_id(favorite_id)
        
        if not favorite:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Favorite not found"
            )
        
        if favorite.user_id != user_id:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="Not authorized to remove this favorite"
            )
        
        return await self.favorite_repo.delete(favorite_id)


class AlertService:
    def __init__(self, db: AsyncSession):
        self.db = db
        self.alert_repo = AlertRepository(db)
        self.product_repo = ProductRepository(db)

    async def get_user_alerts(self, user_id: int) -> List[Alert]:
        """Get all alerts for a user."""
        return await self.alert_repo.get_user_alerts(user_id)

    async def create_alert(self, user_id: int, alert_in: AlertCreate) -> Alert:
        """Create a new price alert."""
        # Check if product exists
        product = await self.product_repo.get_by_id(alert_in.product_id)
        if not product:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Product not found"
            )

        # Check if alert already exists for this product
        existing = await self.alert_repo.get_by_user_and_product(
            user_id, alert_in.product_id
        )
        if existing:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Alert already exists for this product"
            )

        return await self.alert_repo.create(user_id, alert_in)

    async def update_alert(self, alert_id: int, alert_in: AlertUpdate, user_id: int) -> Alert:
        """Update an existing alert."""
        alert = await self.alert_repo.get_by_id(alert_id)
        
        if not alert:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Alert not found"
            )
        
        if alert.user_id != user_id:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="Not authorized to update this alert"
            )
        
        return await self.alert_repo.update(alert, alert_in)

    async def delete_alert(self, alert_id: int, user_id: int) -> bool:
        """Delete an alert."""
        alert = await self.alert_repo.get_by_id(alert_id)
        
        if not alert:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Alert not found"
            )
        
        if alert.user_id != user_id:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="Not authorized to delete this alert"
            )
        
        return await self.alert_repo.delete(alert_id)
