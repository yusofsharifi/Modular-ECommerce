from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from app.db.session import get_db
from app.models.order import Order, OrderItem
from app.models.cart import CartItem
from app.schemas.order import OrderOut, CreateOrderIn
from app.api.v1.auth.router import get_current_user
from app.tasks.email import send_order_email
import math

router = APIRouter(prefix="/orders", tags=["Orders"])

def calc_shipping(cart_items):
    # Simple shipping: 50,000 per item, max 250,000
    shipping = min(50000 * len(cart_items), 250000)
    return shipping

@router.post("", response_model=OrderOut)
async def create_order(
    order_in: CreateOrderIn,
    db: AsyncSession = Depends(get_db),
    user=Depends(get_current_user)
):
    result = await db.execute(select(CartItem).where(CartItem.user_id == user.id))
    cart_items = result.scalars().all()
    if not cart_items:
        raise HTTPException(status_code=400, detail="Cart empty")
    total = 0
    order_items = []
    for item in cart_items:
        # Here, ideally fetch price from ProductVariant
        price = 100000  # mock price
        total += price * item.quantity
        order_items.append(OrderItem(product_variant_id=item.product_variant_id, qty=item.quantity, price=price))
    shipping_cost = calc_shipping(cart_items)
    order = Order(user_id=user.id, total_amount=total, shipping_cost=shipping_cost)
    db.add(order)
    await db.commit()
    await db.refresh(order)
    for oi in order_items:
        oi.order_id = order.id
        db.add(oi)
    await db.commit()
    # Clear cart
    await db.execute(delete(CartItem).where(CartItem.user_id == user.id))
    await db.commit()
    # Send order email via Celery
    send_order_email.delay(order.id, user.email)
    return OrderOut(
        id=order.id,
        total_amount=order.total_amount,
        shipping_cost=order.shipping_cost,
        status=order.status,
        items=[{"product_variant_id": oi.product_variant_id, "qty": oi.qty, "price": oi.price} for oi in order_items],
        created_at=order.created_at
    )

@router.get("", response_model=list[OrderOut])
async def list_orders(
    db: AsyncSession = Depends(get_db),
    user=Depends(get_current_user)
):
    result = await db.execute(select(Order).where(Order.user_id == user.id))
    orders = result.scalars().all()
    return [OrderOut(
        id=o.id,
        total_amount=o.total_amount,
        shipping_cost=o.shipping_cost,
        status=o.status,
        items=[],  # populate from OrderItem
        created_at=o.created_at
    ) for o in orders]

@router.get("/{order_id}", response_model=OrderOut)
async def get_order(
    order_id: int,
    db: AsyncSession = Depends(get_db),
    user=Depends(get_current_user)
):
    result = await db.execute(select(Order).where(Order.id == order_id, Order.user_id == user.id))
    order = result.scalars().first()
    if not order:
        raise HTTPException(status_code=404, detail="Order not found")
    items_result = await db.execute(select(OrderItem).where(OrderItem.order_id == order.id))
    items = items_result.scalars().all()
    return OrderOut(
        id=order.id,
        total_amount=order.total_amount,
        shipping_cost=order.shipping_cost,
        status=order.status,
        items=[{"product_variant_id": i.product_variant_id, "qty": i.qty, "price": i.price} for i in items],
        created_at=order.created_at
    )