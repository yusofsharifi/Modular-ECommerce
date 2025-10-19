from fastapi import APIRouter, Request, Depends, HTTPException
from app.services.payments import get_gateway
from app.models.payment import Payment
from app.db.session import get_db
from sqlalchemy.ext.asyncio import AsyncSession
import os
from app.api.v1.auth.router import get_current_user

router = APIRouter(prefix="/payments/gateway", tags=["Payments"])

@router.post("/create")
async def create_payment(
    order_id: int,
    gateway: str = "zarinpal",
    db: AsyncSession = Depends(get_db),
    user=Depends(get_current_user)
):
    # Amount and user info should come from order
    amount = 100000  # fetch from order (simplified here)
    gateway_obj = get_gateway(gateway)
    result = await gateway_obj.create_payment(amount, order_id, user)
    # Log payment to DB
    payment = Payment(order_id=order_id, provider=gateway, status="pending", amount=amount, metadata=result)
    db.add(payment)
    await db.commit()
    await db.refresh(payment)
    return {"payment_url": result["payment_url"], "payment_id": payment.id}

@router.post("/webhook/{gateway}")
async def payment_webhook(gateway: str, request: Request, db: AsyncSession = Depends(get_db)):
    gateway_obj = get_gateway(gateway)
    data = await request.json()
    res = await gateway_obj.callback_handler(data)
    # Log transaction result
    payment_id = data.get("payment_id")
    if payment_id:
        from sqlalchemy import update
        await db.execute(update(Payment).where(Payment.id == payment_id).values(status=res.get("status", "unknown"), metadata=res))
        await db.commit()
    return res