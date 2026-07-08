from typing import List, Optional
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, and_
from sqlalchemy.orm import selectinload
from app.models.alert import Alert
from app.schemas.favorite import AlertCreate, AlertUpdate


class AlertRepository:
    def __init__(self, db: AsyncSession):
        self.db = db

    async def get_user_alerts(self, user_id: int) -> List[Alert]:
        """Get all alerts for a user."""
        result = await self.db.execute(
            select(Alert)
            .options(selectinload(Alert.product).selectinload(Alert.product.store))
            .where(Alert.user_id == user_id)
            .order_by(Alert.created_at.desc())
        )
        return result.scalars().all()

    async def get_by_id(self, alert_id: int) -> Optional[Alert]:
        """Get an alert by ID."""
        result = await self.db.execute(
            select(Alert).where(Alert.id == alert_id)
        )
        return result.scalar_one_or_none()

    async def get_by_user_and_product(self, user_id: int, product_id: int) -> Optional[Alert]:
        """Get an alert by user and product."""
        result = await self.db.execute(
            select(Alert)
            .where(and_(Alert.user_id == user_id, Alert.product_id == product_id))
        )
        return result.scalar_one_or_none()

    async def create(self, user_id: int, alert_in: AlertCreate) -> Alert:
        """Create a new alert."""
        alert = Alert(
            user_id=user_id,
            product_id=alert_in.product_id,
            target_price=alert_in.target_price
        )
        self.db.add(alert)
        await self.db.flush()
        await self.db.refresh(alert)
        return alert

    async def update(self, alert: Alert, alert_in: AlertUpdate) -> Alert:
        """Update an existing alert."""
        update_data = alert_in.model_dump(exclude_unset=True)
        
        for field, value in update_data.items():
            setattr(alert, field, value)
        
        await self.db.flush()
        await self.db.refresh(alert)
        return alert

    async def delete(self, alert_id: int) -> bool:
        """Delete an alert by ID."""
        result = await self.db.execute(
            select(Alert).where(Alert.id == alert_id)
        )
        alert = result.scalar_one_or_none()
        
        if alert:
            await self.db.delete(alert)
            await self.db.flush()
            return True
        return False
