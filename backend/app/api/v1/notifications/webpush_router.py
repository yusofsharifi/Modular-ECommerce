from fastapi import APIRouter, Depends, HTTPException, Request
from sqlalchemy.ext.asyncio import AsyncSession
from app.db.session import get_db
from app.models.push_subscription import PushSubscription
from app.api.v1.auth.router import get_current_user
import pywebpush
import os

router = APIRouter(prefix="/notifications/webpush", tags=["WebPush"])

VAPID_PRIVATE_KEY = os.getenv("VAPID_PRIVATE_KEY")
VAPID_PUBLIC_KEY = os.getenv("VAPID_PUBLIC_KEY")
VAPID_CLAIMS = {"sub": "mailto:admin@yourdomain.com"}

@router.post("/subscribe")
async def register_subscription(request: Request, db: AsyncSession = Depends(get_db), user=Depends(get_current_user)):
    data = await request.json()
    endpoint = data.get("endpoint")
    keys = data.get("keys")
    if not endpoint or not keys:
        raise HTTPException(status_code=400, detail="Missing subscription data")
    # Save subscription for user
    sub = PushSubscription(user_id=user.id, endpoint=endpoint, keys=keys)
    db.add(sub)
    await db.commit()
    return {"detail": "Subscribed"}

@router.post("/send")
async def send_push(user_id: int, message: str, db: AsyncSession = Depends(get_db)):
    result = await db.execute(
        PushSubscription.__table__.select().where(PushSubscription.user_id == user_id)
    )
    sub = result.first()
    if not sub:
        raise HTTPException(status_code=404, detail="No subscription found")
    try:
        pywebpush.webpush(
            subscription_info={"endpoint": sub.endpoint, "keys": sub.keys},
            data=message,
            vapid_private_key=VAPID_PRIVATE_KEY,
            vapid_claims=VAPID_CLAIMS,
        )
        return {"detail": "Push sent"}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))