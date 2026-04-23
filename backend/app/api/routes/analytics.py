from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.api.dependencies import get_db, get_current_tenant
from app.schemas.core import ForecastResponse
# from app.db.models import SalesData

router = APIRouter()

@router.get("/forecast", response_model=ForecastResponse)
async def get_demand_forecast(
    db: Session = Depends(get_db),
    org_id: int = Depends(get_current_tenant)
):
    # In production, you would query SalesData here and run a lightweight
    # model like statsmodels or Prophet.
    
    return ForecastResponse(
        dates=["2026-04-24", "2026-04-25", "2026-04-26"],
        expected_sales=[1200.50, 1450.00, 1100.00],
        ai_insight="Alert: High temperature predicted this weekend; stock up on milk for iced lattes."
    )