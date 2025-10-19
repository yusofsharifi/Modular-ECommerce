import os

API_KEY = os.getenv("INTERNAL_API_KEY", "supersecretkey")

def verify_internal_token(token: str):
    # Simple API key check (could use JWTs for more security)
    return token == API_KEY