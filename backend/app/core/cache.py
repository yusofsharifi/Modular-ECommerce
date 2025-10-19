import os
import redis

REDIS_URL = os.getenv("REDIS_URL", "redis://localhost:6379/0")
redis_client = redis.Redis.from_url(REDIS_URL, decode_responses=True)

def cache_get(key):
    return redis_client.get(key)

def cache_set(key, value, ex=300):
    redis_client.set(key, value, ex=ex)