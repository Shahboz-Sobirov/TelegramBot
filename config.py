"""
Bot configuration.

Set your API keys here or via environment variables:
  export BOT_TOKEN="your-telegram-bot-token"
  export WEATHER_API_KEY="your-openweathermap-api-key"
"""

import os
from dotenv import load_dotenv

load_dotenv()

# ── Telegram Bot Token ────────────────────────────────────────────────
# Get from @BotFather on Telegram
BOT_TOKEN: str = os.getenv("BOT_TOKEN", "")

# ── OpenWeatherMap API Key ────────────────────────────────────────────
# Get free key at https://openweathermap.org/api
WEATHER_API_KEY: str = os.getenv("WEATHER_API_KEY", "")
