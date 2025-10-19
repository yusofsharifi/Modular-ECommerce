from fastapi import APIRouter
from app.core.cache import cache_get, cache_set
import json

router = APIRouter(prefix="/categories", tags=["Categories"])

@router.get("/list")
async def list_categories():
    cache_key = "categories:list"
    cached = cache_get(cache_key)
    if cached:
        return json.loads(cached)
    # ... fetch categories ...
    categories = []  # Replace with real query
    cache_set(cache_key, json.dumps(categories), ex=600)
    return categories