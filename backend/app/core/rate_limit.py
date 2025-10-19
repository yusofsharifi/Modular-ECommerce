from fastapi_limiter import FastAPILimiter
from fastapi import FastAPI

import os
import redis.asyncio as aioredis

async def init_rate_limiter(app: FastAPI):
    redis_url = os.getenv("REDIS_URL", "redis://localhost:6379/0")
    redis = aioredis.from_url(redis_url)
    await FastAPILimiter.init(redis)