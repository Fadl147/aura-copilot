from fastapi import APIRouter, Depends, HTTPException, BackgroundTasks
from sqlalchemy.orm import Session
from app.api.dependencies import get_db, get_current_tenant
from app.schemas.core import POSIngestRequest, POSIngestResponse
from app.db.models import SalesData
from app.core.weather import fetch_local_weather

router = APIRouter()

@router.post("/ingest", response_model=POSIngestResponse)
async def ingest_sales(
    payload: POSIngestRequest,
    db: Session = Depends(get_db),
    org_id: int = Depends(get_current_tenant)
):
    # Fetch weather context (Async so it doesn't block heavily)
    weather_data = await fetch_local_weather(payload.lat, payload.lon)
    
    weather_condition = weather_data["condition"] if weather_data else None
    temp_c = weather_data["temperature_c"] if weather_data else None

    # Convert Pydantic items to dict for JSON column
    items_json = [item.model_dump() for item in payload.items]

    new_sale = SalesData(
        org_id=org_id,
        amount=payload.amount,
        items_json=items_json,
        weather_condition=weather_condition,
        temperature_c=temp_c
    )
    
    try:
        db.add(new_sale)
        db.commit()
        db.refresh(new_sale)
    except Exception as e:
        db.rollback()
        raise HTTPException(status_code=500, detail="Database insertion failed")

    insight = f"Logged with {weather_condition} at {temp_c}°C." if weather_data else "Logged without weather context."
    
    return POSIngestResponse(
        status="success",
        sale_id=new_sale.id,
        weather_context=insight
    )