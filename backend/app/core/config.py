import os
from pydantic_settings import BaseSettings
from pydantic import Field

class Settings(BaseSettings):
    PROJECT_NAME: str = "Aura AI Backend"
    VERSION: str = "0.1.0"
    API_V1_STR: str = "/api/v1"
    
    # Database configuration
    # Ensure your DATABASE_URL uses the pgvector enabled postgres instance
    DATABASE_URL: str = Field(..., env="DATABASE_URL")
    
    # External APIs
    OPENAI_API_KEY: str = Field(..., env="OPENAI_API_KEY")
    WEATHER_API_KEY: str = Field(..., env="WEATHER_API_KEY")
    
    # Authentication (e.g., Clerk JWT Issuer)
    CLERK_SECRET_KEY: str | None = None
    
    class Config:
        env_file = ".env"
        case_sensitive = True

settings = Settings()