from fastapi import APIRouter, Request, Depends
from sqlalchemy.orm import Session
from analytics_service.db import get_db
from analytics_service.models import VisitorEvent
from sqlalchemy import func, desc

analytics_router = APIRouter()

@analytics_router.post("/event")
async def log_event(request: Request, db: Session = Depends(get_db)):
    data = await request.json()
    event = VisitorEvent(**data)
    db.add(event)
    db.commit()
    return {"status": "ok"}

@analytics_router.get("/summary")
def summary(db: Session = Depends(get_db)):
    total_views = db.query(func.count(VisitorEvent.id)).filter(VisitorEvent.action == "page_view").scalar()
    total_sessions = db.query(func.count(func.distinct(VisitorEvent.session_id))).scalar()
    avg_duration = db.query(func.avg(VisitorEvent.duration)).scalar()
    return {
        "total_views": total_views,
        "total_sessions": total_sessions,
        "avg_duration": avg_duration,
    }

@analytics_router.get("/top-products")
def top_products(db: Session = Depends(get_db), limit: int = 10):
    rows = (
        db.query(VisitorEvent.product_id, func.count().label("views"))
        .filter(VisitorEvent.action == "product_view", VisitorEvent.product_id != None)
        .group_by(VisitorEvent.product_id)
        .order_by(desc("views"))
        .limit(limit)
        .all()
    )
    return [{"product_id": r.product_id, "views": r.views} for r in rows]

@analytics_router.get("/traffic")
def traffic(db: Session = Depends(get_db)):
    by_referrer = (
        db.query(VisitorEvent.referrer, func.count().label("count"))
        .group_by(VisitorEvent.referrer)
        .order_by(desc("count"))
        .all()
    )
    by_device = (
        db.query(VisitorEvent.device, func.count().label("count"))
        .group_by(VisitorEvent.device)
        .order_by(desc("count"))
        .all()
    )
    return {
        "referrers": [{"referrer": r.referrer, "count": r.count} for r in by_referrer],
        "devices": [{"device": d.device, "count": d.count} for d in by_device],
    }