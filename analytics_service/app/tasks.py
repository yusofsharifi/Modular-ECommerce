from celery import Celery
import os
from analytics_service.db import SessionLocal
from analytics_service.models import VisitorEvent
from sqlalchemy import func

celery_app = Celery(
    "analytics_tasks",
    broker=os.getenv("CELERY_BROKER_URL", "redis://localhost:6379/0"),
    backend=os.getenv("CELERY_RESULT_BACKEND", "redis://localhost:6379/1"),
)

@celery_app.task
def daily_report():
    db = SessionLocal()
    total_views = db.query(func.count(VisitorEvent.id)).filter(VisitorEvent.action == "page_view").scalar()
    top_products = (
        db.query(VisitorEvent.product_id, func.count().label("views"))
        .filter(VisitorEvent.action == "product_view", VisitorEvent.product_id != None)
        .group_by(VisitorEvent.product_id)
        .order_by(func.count().desc())
        .limit(5)
        .all()
    )
    print("[DAILY REPORT]")
    print("Total views:", total_views)
    print("Top products:", top_products)
    db.close()

from celery.schedules import crontab

celery_app.conf.beat_schedule = {
    "daily-analytics-report": {
        "task": "analytics_service.app.tasks.daily_report",
        "schedule": crontab(hour=2, minute=0),
    },
}