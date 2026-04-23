from typing import Generator
from fastapi import Depends, HTTPException, status, Security
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from sqlalchemy.orm import Session
from app.db.session import SessionLocal

security = HTTPBearer()

def get_db() -> Generator:
    """Provides a transactional database session."""
    try:
        db = SessionLocal()
        yield db
    finally:
        db.close()

async def get_current_tenant(
    credentials: HTTPAuthorizationCredentials = Security(security)
) -> int:
    """
    Validates the Auth Token (e.g., Clerk) and extracts the Organization ID.
    Enforces Multi-Tenancy / RLS at the application layer.
    """
    token = credentials.credentials
    
    # TODO: In production, verify the JWT signature via Clerk's public key here.
    # For now, we mock the extraction of the org_id.
    if not token:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Missing authentication token",
        )
    
    # MOCK: Assuming token verification succeeded and returned org_id = 1
    org_id = 1 
    return org_id