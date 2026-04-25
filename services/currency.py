"""
Currency exchange rate service.
Fetches real-time rates and converts to UZS.
Uses the free Open Exchange Rates API (no key required).
"""

import logging
import asyncio
from datetime import datetime
from typing import Optional

import aiohttp

logger = logging.getLogger(__name__)

EXCHANGE_API_URL = "https://open.er-api.com/v6/latest/USD"


async def get_currency_rates() -> Optional[dict]:
    """
    Fetch current exchange rates relative to UZS.

    Returns dict:
        {
            "USD": 12750.00,   # 1 USD = X UZS
            "EUR": 13980.50,   # 1 EUR = X UZS
            "RUB": 137.25,     # 1 RUB = X UZS
            "updated": "2025-01-15 14:30",
        }

    Raises Exception on network / API errors.
    """
    timeout = aiohttp.ClientTimeout(total=10)

    try:
        async with aiohttp.ClientSession(timeout=timeout) as session:
            async with session.get(EXCHANGE_API_URL) as resp:
                if resp.status != 200:
                    body = await resp.text()
                    logger.error("Currency API error %s: %s", resp.status, body)
                    raise Exception(f"Currency API returned status {resp.status}")

                data = await resp.json()
                rates = data.get("rates", {})

                uzs_per_usd = rates.get("UZS", 0)
                eur_per_usd = rates.get("EUR", 0)
                rub_per_usd = rates.get("RUB", 0)

                if not all([uzs_per_usd, eur_per_usd, rub_per_usd]):
                    logger.error("Missing currency rates in API response")
                    raise Exception("Incomplete currency data")

                # Cross-rate calculations:
                # 1 EUR = (1 / eur_per_usd) USD = (uzs_per_usd / eur_per_usd) UZS
                # 1 RUB = (1 / rub_per_usd) USD = (uzs_per_usd / rub_per_usd) UZS
                return {
                    "USD": round(uzs_per_usd, 2),
                    "EUR": round(uzs_per_usd / eur_per_usd, 2),
                    "RUB": round(uzs_per_usd / rub_per_usd, 2),
                    "updated": datetime.utcnow().strftime("%Y-%m-%d %H:%M UTC"),
                }

    except asyncio.TimeoutError:
        logger.error("Currency API timeout")
        raise Exception("Currency API timeout")
    except aiohttp.ClientError as e:
        logger.error("Currency API network error: %s", e)
        raise
