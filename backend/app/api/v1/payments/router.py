from fastapi import APIRouter, Depends, HTTPException, Request
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, update
from app.db.session import get_db
from app.models.payment import Payment
from app.models.order import Order
from app.api.v1.auth.router import get_current_user

router = APIRouter(prefix="/payments", tags=["Payments"])

@router.post("/create")
async def create_payment(
    order_id: int,
    db: AsyncSession = Depends(get_db),
    user=Depends(get_current_user)
):
    # Create payment record and return mock payment URL
    result = await db.execute(select(Order).where(Order.id == order_id, Order.user_id == user.id))
    order = result.scalars().first()
    if not order:
        raise HTTPException(status_code=404, detail="Order not found")
    payment = Payment(order_id=order.id, provider="mock", status="pending", amount=order.total_amount, metadata={})
    db.add(payment)
    await db.commit()
    await db.refresh(payment)
    payment_url = f"https://mockpay.local/pay/{payment.id}"
    return {"payment_url": payment_url}

@router.post("/webhook")
async def payment_webhook(
    request: Request,
    db: AsyncSession = Depends(get_db),
):
    body = await request.json()
    payment_id = body.get("payment_id")
    status = body.get("status")
    if not payment_id or not status:
        raise HTTPException(status_code=400, detail="Missing payment data")
    # Mark payment as paid, update order
    result = await db.execute(select(Payment).where(Payment.id == payment_id))
    payment = result.scalars().first()
    if not payment:
        raise HTTPException(status_code=404, detail="Payment not found")
    await db.execute(update(Payment).where(Payment.id == payment_id).values(status=status))
    await db.execute(update(Order).where(Order.id == payment.order_id).values(status="paid"))
    await db.commit()
    return {"detail": "Payment updated"}