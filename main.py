"""
Telegram Bot – Weather & Currency Exchange Rates
Supports: 🇺🇿 O'zbekcha | 🇬🇧 English | 🇷🇺 Русский

Entry point. Run with:
    python main.py
"""

import asyncio
import logging
import sys

from aiogram import Bot, Dispatcher
from aiogram.client.default import DefaultBotProperties

from config import BOT_TOKEN
from handlers.start import router as start_router
from handlers.weather import router as weather_router
from handlers.currency import router as currency_router

# ── Logging ───────────────────────────────────────────────────────────

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s │ %(levelname)-8s │ %(name)s │ %(message)s",
    datefmt="%Y-%m-%d %H:%M:%S",
    stream=sys.stdout,
)
logger = logging.getLogger(__name__)


# ── Main ──────────────────────────────────────────────────────────────

async def main():
    # Validate token
    if not BOT_TOKEN or BOT_TOKEN == "YOUR_BOT_TOKEN_HERE":
        logger.error(
            "❌ BOT_TOKEN is not set! "
            "Set it in .env file or via environment variable."
        )
        sys.exit(1)

    bot = Bot(
        token=BOT_TOKEN,
        default=DefaultBotProperties(parse_mode="HTML"),
    )

    dp = Dispatcher()

    # Register routers (order matters – start first for /start & lang)
    dp.include_router(start_router)
    dp.include_router(weather_router)
    dp.include_router(currency_router)

    logger.info("🤖 Bot is starting...")
    logger.info("   Press Ctrl+C to stop.")

    try:
        await dp.start_polling(bot, allowed_updates=["message", "callback_query"])
    except KeyboardInterrupt:
        logger.info("⚠️  Received stop signal")
    except Exception as e:
        logger.error(f"❌ Unexpected error: {e}")
    finally:
        await bot.session.close()
        logger.info("🛑 Bot stopped.")


if __name__ == "__main__":
    asyncio.run(main())
