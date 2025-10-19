from fastapi import APIRouter, Query
from app.core.cache import cache_get, cache_set
import json

router = APIRouter(prefix="/products", tags=["Products"])

@router.get("/list")
async def list_products(q: str = "", page: int = 1, limit: int = 20):
    cache_key = f"products:{q}:{page}:{limit}"
    cached = cache_get(cache_key)
    if cached:
        return json.loads(cached)
    # ... fetch products from DB ...
    products = {"items": [], "total": 0}  # Replace with real query
    cache_set(cache_key, json.dumps(products), ex=300)
    return products