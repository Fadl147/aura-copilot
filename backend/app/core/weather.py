import httpx
import logging
from typing import Optional, Dict, Any
from app.core.config import settings # Assumes a Pydantic settings file

logger = logging.getLogger(__name__)

async def fetch_local_weather(lat: float, lon: float) -> Optional[Dict[str, Any]]:
    """
    Fetches current weather data from OpenWeather API asynchronously.
    Fails gracefully if the external API is down.
    """
    url = "https://api.openweathermap.org/data/2.5/weather"
    params = {
        "lat": lat,
        "lon": lon,
        "appid": settings.WEATHER_API_KEY,
        "units": "metric" # Crucial for Celsius correlation
    }

    try:
        async with httpx.AsyncClient(timeout=5.0) as client:
            response = await client.get(url, params=params)
            response.raise_for_status()
            data = response.json()
            
            return {
                "condition": data["weather"][0]["main"],
                "temperature_c": data["main"]["temp"],
                "humidity": data["main"]["humidity"]
            }
            
    except httpx.HTTPStatusError as e:
        logger.error(f"Weather API returned error: {e.response.status_code}")
        return None
    except Exception as e:
        logger.error(f"Failed to fetch weather: {str(e)}")
        return None