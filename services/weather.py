"""
OpenWeatherMap API service.
Fetches current weather by city name or geographic coordinates.
"""

import logging
import asyncio
from typing import Optional

import aiohttp

from config import WEATHER_API_KEY

logger = logging.getLogger(__name__)

WEATHER_API_URL = "https://api.openweathermap.org/data/2.5/weather"


async def get_weather_by_city(city: str, lang: str = "en") -> Optional[dict]:
    """
    Fetch current weather for a city name.
    Returns parsed weather dict or None if city not found.
    Raises Exception on network / API errors.
    """
    params = {
        "q": city,
        "appid": WEATHER_API_KEY,
        "units": "metric",
        "lang": lang,
    }
    return await _fetch_weather(params)


async def get_weather_by_location(lat: float, lon: float, lang: str = "en") -> Optional[dict]:
    """
    Fetch current weather for geographic coordinates.
    Returns parsed weather dict or None on failure.
    Raises Exception on network / API errors.
    """
    params = {
        "lat": lat,
        "lon": lon,
        "appid": WEATHER_API_KEY,
        "units": "metric",
        "lang": lang,
    }
    return await _fetch_weather(params)


async def _fetch_weather(params: dict) -> Optional[dict]:
    """Internal helper – calls the API and parses the response."""
    timeout = aiohttp.ClientTimeout(total=10)

    try:
        async with aiohttp.ClientSession(timeout=timeout) as session:
            async with session.get(WEATHER_API_URL, params=params) as resp:
                if resp.status == 404:
                    logger.info("City not found: %s", params.get("q", "location"))
                    return None  # City not found

                if resp.status != 200:
                    body = await resp.text()
                    logger.error("Weather API error %s: %s", resp.status, body)
                    raise Exception(f"Weather API returned status {resp.status}")

                data = await resp.json()
                return _parse_weather(data)

    except asyncio.TimeoutError:
        logger.error("Weather API timeout")
        raise Exception("Weather API timeout")
    except aiohttp.ClientError as e:
        logger.error("Weather API network error: %s", e)
        raise


def _parse_weather(data: dict) -> dict:
    """Extract relevant fields from the OpenWeatherMap response."""
    return {
        "city": data.get("name", "Unknown"),
        "temp": round(data["main"]["temp"], 1),
        "desc": data["weather"][0]["description"].capitalize(),
        "humidity": data["main"]["humidity"],
        "wind": data["wind"]["speed"],
        "feels_like": round(data["main"]["feels_like"], 1),
    }
