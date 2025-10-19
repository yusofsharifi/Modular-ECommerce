from celery import Celery
import os
from app.services.payments import get_gateway
from app.models.payment import Payment
from app.db.session import AsyncSessionLocal
from sqlalchemy import select, update

celery_app = Celery(
    "tasks",
    broker=os.getenv("CELERY_BROKER_URL", "redis://localhost:6379/0"),
    backend=os.getenv("CELERY_RESULT_BACKEND", "redis://localhost:6379/1"),
)

@celery_app.task
def retry_pending_payments():
    async def _verify():
        async with AsyncSessionLocal() as db:
            result = await db.execute(select(Payment).where(Payment.status == "pending"))
            payments = result.scalars().all()
            for payment in payments:
                gateway_obj = get_gateway(payment.provider)
                res = await gateway_obj.verify_payment(payment.metadata)
                status = res.get("status", "pending")
                await db.execute(update(Payment).where(Payment.id == payment.id).values(status=status, metadata=res))
            await db.commit()
    import asyncio
    asyncio.run(_verify())

# Schedule every 10 minutes (Celery beat config)
from celery.schedules import crontab

celery_app.conf.beat_schedule = {
    "verify-pending-payments": {
        "task": "app.tasks.payment_verify.retry_pending_payments",
        "schedule": crontab(minute="*/10"),
    },
}