from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.core.config import settings
from app.api.routes import sales, chat, analytics

# Initialize FastAPI application
app = FastAPI(
    title=settings.PROJECT_NAME,
    version=settings.VERSION,
    openapi_url=f"{settings.API_V1_STR}/openapi.json"
)

# Configure CORS (Critical for connecting the Next.js frontend)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"], # Update with production frontend URL later
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include Routers
app.include_router(
    sales.router, 
    prefix=f"{settings.API_V1_STR}/sales", 
    tags=["Sales Ingestion"]
)
app.include_router(
    chat.router, 
    prefix=f"{settings.API_V1_STR}/ai", 
    tags=["AI Core"]
)
app.include_router(
    analytics.router, 
    prefix=f"{settings.API_V1_STR}/analytics", 
    tags=["Analytics & Dashboard"]
)

@app.get("/health", tags=["Health"])
def health_check():
    """Simple health check endpoint for load balancers."""
    return {"status": "ok", "version": settings.VERSION}