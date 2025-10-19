from fastapi import FastAPI
from analytics_service.routes import analytics_router

app = FastAPI(title="Visitor Analytics Service", version="1.0.0")

app.include_router(analytics_router, prefix="/analytics")