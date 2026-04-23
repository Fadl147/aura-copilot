from pydantic import BaseModel, Field
from typing import List, Dict, Any, Optional
from datetime import datetime

# --- Sales Schemas ---
class POSItem(BaseModel):
    item_name: str
    quantity: int
    price_per_unit: float

class POSIngestRequest(BaseModel):
    amount: float = Field(..., gt=0, description="Total sale amount")
    items: List[POSItem]
    lat: float = Field(..., description="Latitude for weather correlation")
    lon: float = Field(..., description="Longitude for weather correlation")

class POSIngestResponse(BaseModel):
    status: str
    sale_id: int
    weather_context: Optional[str] = None

# --- Analytics Schemas ---
class ForecastResponse(BaseModel):
    dates: List[str]
    expected_sales: List[float]
    ai_insight: str

# --- AI Chat Schemas ---
class RAGQuery(BaseModel):
    question: str = Field(..., min_length=3, description="The user's question about reviews")

class RAGResponse(BaseModel):
    answer: str