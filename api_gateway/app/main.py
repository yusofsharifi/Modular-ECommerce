from fastapi import FastAPI, Request, HTTPException
import httpx
import os
from api_gateway.auth import verify_internal_token

app = FastAPI(title="API Gateway")

# Microservice URLs (internal docker network addresses)
SERVICES = {
    "auth": os.getenv("AUTH_SERVICE_URL", "http://auth:8000"),
    "products": os.getenv("PRODUCTS_SERVICE_URL", "http://products:8000"),
    "analytics": os.getenv("ANALYTICS_SERVICE_URL", "http://analytics:8001"),
    "cms": os.getenv("CMS_SERVICE_URL", "http://cms:8002"),
}

API_KEY = os.getenv("INTERNAL_API_KEY", "supersecretkey")

@app.middleware("http")
async def internal_auth_middleware(request: Request, call_next):
    # Check for internal JWT/API key in headers for inter-service calls
    if request.url.path.startswith("/internal/"):
        token = request.headers.get("X-Internal-Token")
        if not token or not verify_internal_token(token):
            raise HTTPException(status_code=401, detail="Unauthorized service call")
    response = await call_next(request)
    return response

@app.api_route("/{service}/{path:path}", methods=["GET", "POST", "PUT", "DELETE", "PATCH"])
async def proxy(service: str, path: str, request: Request):
    if service not in SERVICES:
        raise HTTPException(status_code=404, detail="Service not found")
    url = f"{SERVICES[service]}/{path}"
    method = request.method
    headers = dict(request.headers)
    # Add API key for internal authentication
    headers["X-Internal-Token"] = API_KEY
    async with httpx.AsyncClient() as client:
        req_data = await request.body()
        resp = await client.request(
            method, url, headers=headers,
            content=req_data if req_data else None,
            params=dict(request.query_params)
        )
    return resp.json()