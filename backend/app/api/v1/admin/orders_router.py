from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, update
from app.db.session import get_db
from app.models.order import Order
from app.api.v1.auth.router import require_role
from app.schemas.order import OrderOut

router = APIRouter(prefix="/admin/orders", tags=["Admin Orders"])

@router.get("", response_model=list[OrderOut])
async def list_orders(db: AsyncSession = Depends(get_db), admin=Depends(require_role("admin"))):
    result = await db.execute(select(Order))
    orders = result.scalars().all()
    return [OrderOut(
        id=o.id,
        total_amount=o.total_amount,
        shipping_cost=o.shipping_cost,
        status=o.status,
        items=[],
        created_at=o.created_at,
    ) for o in orders]

@router.put("/{order_id}")
async def update_order_status(order_id: int, status: str, db: AsyncSession = Depends(get_db), admin=Depends(require_role("admin"))):
    result = await db.execute(select(Order).where(Order.id == order_id))
    order = result.scalars().first()
    if not order:
        raise HTTPException(status_code=404, detail="Order not found")
    order.status = status
    db.add(order)
    await db.commit()
    await db.refresh(order)
    return {"detail": "Order status updated", "order_id": order.id, "new_status": status}