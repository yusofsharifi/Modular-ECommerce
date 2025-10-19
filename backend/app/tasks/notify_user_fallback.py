from celery import Celery
import os
from app.tasks.tasks import send_sms_otp, send_order_email

celery_app = Celery(
    "tasks",
    broker=os.getenv("CELERY_BROKER_URL", "redis://localhost:6379/0"),
    backend=os.getenv("CELERY_RESULT_BACKEND", "redis://localhost:6379/1"),
)

@celery_app.task
def notify_user_fallback(user_id, phone, email, message):
    # If push fails, fallback to SMS or email
    try:
        send_sms_otp(user_id, phone, message)
        send_order_email(user_id)
    except Exception as e:
        print("Fallback notification failed:", e)