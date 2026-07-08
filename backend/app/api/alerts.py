from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession
from app.database.session import get_db
from app.schemas.favorite import AlertCreate, AlertUpdate, AlertResponse
from app.services.favorite_service import AlertService
from app.core.deps import get_current_active_user
from app.models.user import User

router = APIRouter(prefix="/alerts", tags=["Alerts"])


@router.get("", response_model=list[AlertResponse])
async def get_alerts(
    current_user: User = Depends(get_current_active_user),
    db: AsyncSession = Depends(get_db)
):
    """Get all alerts for the current user."""
    alert_service = AlertService(db)
    alerts = await alert_service.get_user_alerts(current_user.id)
    return alerts


@router.post("", response_model=AlertResponse, status_code=status.HTTP_201_CREATED)
async def create_alert(
    alert_in: AlertCreate,
    current_user: User = Depends(get_current_active_user),
    db: AsyncSession = Depends(get_db)
):
    """Create a new price alert."""
    alert_service = AlertService(db)
    return await alert_service.create_alert(current_user.id, alert_in)


@router.put("/{alert_id}", response_model=AlertResponse)
async def update_alert(
    alert_id: int,
    alert_in: AlertUpdate,
    current_user: User = Depends(get_current_active_user),
    db: AsyncSession = Depends(get_db)
):
    """Update an existing alert."""
    alert_service = AlertService(db)
    return await alert_service.update_alert(alert_id, alert_in, current_user.id)


@router.delete("/{alert_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_alert(
    alert_id: int,
    current_user: User = Depends(get_current_active_user),
    db: AsyncSession = Depends(get_db)
):
    """Delete an alert."""
    alert_service = AlertService(db)
    await alert_service.delete_alert(alert_id, current_user.id)
