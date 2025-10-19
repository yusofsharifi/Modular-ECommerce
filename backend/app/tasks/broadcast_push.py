from celery import Celery
import os
from app.db.session import AsyncSessionLocal
from app.models.push_subscription import PushSubscription
import pywebpush

celery_app = Celery(
    "tasks",
    broker=os.getenv("CELERY_BROKER_URL", "redis://localhost:6379/0"),
    backend=os.getenv("CELERY_RESULT_BACKEND", "redis://localhost:6379/1"),
)

VAPID_PRIVATE_KEY = os.getenv("VAPID_PRIVATE_KEY")
VAPID_CLAIMS = {"sub": "mailto:admin@yourdomain.com"}

@celery_app.task
def broadcast_marketing_push(message: str):
    async def _broadcast():
        async with AsyncSessionLocal() as db:
            result = await db.execute(PushSubscription.__table__.select())
            subs = result.fetchall()
            for sub in subs:
                try:
                    pywebpush.webpush(
                        subscription_info={"endpoint": sub.endpoint, "keys": sub.keys},
                        data=message,
                        vapid_private_key=VAPID_PRIVATE_KEY,
                        vapid_claims=VAPID_CLAIMS,
                    )
                except Exception as e:
                    print("Push failed:", e)
    import asyncio
    asyncio.run(_broadcast())