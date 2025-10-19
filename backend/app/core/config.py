from pydantic import BaseSettings

class Settings(BaseSettings):
    PROJECT_NAME: str = "Modular E-Commerce API"
    PROJECT_VERSION: str = "0.1.0"
    DB_URL: str = "postgresql+asyncpg://postgres:postgres@localhost:5432/ecommerce"
    # Add more settings as needed

settings = Settings()