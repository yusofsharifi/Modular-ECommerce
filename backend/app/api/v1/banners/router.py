from fastapi import APIRouter
from app.core.cache import cache_get, cache_set
import json

router = APIRouter(prefix="/banners", tags=["Banners"])

@router.get("/active")
async def get_active_banners():
    cache_key = "banners:active"
    cached = cache_get(cache_key)
    if cached:
        return json.loads(cached)
    # ... fetch active banners ...
    banners = []  # Replace with real query
    cache_set(cache_key, json.dumps(banners), ex=300)
    return banners