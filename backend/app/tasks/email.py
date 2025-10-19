from celery import Celery
import os

celery_app = Celery(
    "tasks",
    broker=os.getenv("CELERY_BROKER_URL", "redis://localhost:6379/0"),
    backend=os.getenv("CELERY_RESULT_BACKEND", "redis://localhost:6379/1"),
)

@celery_app.task
def send_order_email(order_id, user_email):
    # Mock sending email
    print(f"Email sent to {user_email} for order {order_id}")