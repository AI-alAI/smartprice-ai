from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession
from app.database.session import get_db
from app.schemas.admin import SystemStats, UserUpdateAdmin
from app.schemas.user import UserResponse
from app.schemas.product import ProductResponse
from app.services.admin_service import AdminService
from app.core.deps import get_current_admin_user
from app.models.user import User

router = APIRouter(prefix="/admin", tags=["Admin"])


@router.get("/stats", response_model=SystemStats)
async def get_system_stats(
    current_user: User = Depends(get_current_admin_user),
    db: AsyncSession = Depends(get_db)
):
    """Get comprehensive system statistics (Admin only)."""
    admin_service = AdminService(db)
    return await admin_service.get_system_stats()


@router.get("/users", response_model=list[UserResponse])
async def get_all_users(
    skip: int = 0,
    limit: int = 100,
    current_user: User = Depends(get_current_admin_user),
    db: AsyncSession = Depends(get_db)
):
    """Get all users (Admin only)."""
    admin_service = AdminService(db)
    return await admin_service.get_all_users(skip=skip, limit=limit)


@router.put("/users/{user_id}", response_model=UserResponse)
async def update_user(
    user_id: int,
    user_update: UserUpdateAdmin,
    current_user: User = Depends(get_current_admin_user),
    db: AsyncSession = Depends(get_db)
):
    """Update user status (Admin only)."""
    admin_service = AdminService(db)
    try:
        return await admin_service.update_user(user_id, user_update)
    except ValueError as e:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=str(e)
        )


@router.get("/products", response_model=list[ProductResponse])
async def get_all_products(
    skip: int = 0,
    limit: int = 100,
    current_user: User = Depends(get_current_admin_user),
    db: AsyncSession = Depends(get_db)
):
    """Get all products (Admin only)."""
    admin_service = AdminService(db)
    return await admin_service.get_all_products(skip=skip, limit=limit)


@router.delete("/products/{product_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_product(
    product_id: int,
    current_user: User = Depends(get_current_admin_user),
    db: AsyncSession = Depends(get_db)
):
    """Delete a product (Admin only)."""
    admin_service = AdminService(db)
    try:
        await admin_service.delete_product(product_id)
    except ValueError as e:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=str(e)
        )
