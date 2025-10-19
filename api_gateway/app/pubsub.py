import os
import asyncio
import redis

REDIS_HOST = os.getenv("REDIS_HOST", "redis")
REDIS_PORT = int(os.getenv("REDIS_PORT", 6379))

def get_redis():
    return redis.Redis(host=REDIS_HOST, port=REDIS_PORT, decode_responses=True)

async def publish(channel: str, message: str):
    r = get_redis()
    r.publish(channel, message)

async def subscribe(channel: str):
    r = get_redis()
    pubsub = r.pubsub()
    pubsub.subscribe(channel)
    while True:
        message = pubsub.get_message()
        if message and message['type'] == 'message':
            yield message['data']
        await asyncio.sleep(0.1)