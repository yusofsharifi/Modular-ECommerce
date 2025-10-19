from fastapi import APIRouter, Depends
from fastapi_limiter.depends import RateLimiter

router = APIRouter(prefix="/auth", tags=["Auth"])

@router.post("/login", dependencies=[Depends(RateLimiter(times=5, seconds=60))])
async def login_user():
    # ... login logic ...
    return {"detail": "Login attempt"}