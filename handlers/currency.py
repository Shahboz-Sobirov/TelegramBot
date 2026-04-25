"""
Currency exchange rate handler.
Fetches and displays USD, EUR, RUB → UZS rates.
"""

import logging

from aiogram import Router, F
from aiogram.types import Message

from handlers.start import get_user_lang
from locales.translations import get_text
from services.currency import get_currency_rates

logger = logging.getLogger(__name__)
router = Router()

# ── Currency flag mapping ─────────────────────────────────────────────

CURRENCY_FLAGS: dict[str, str] = {
    "USD": "🇺🇸",
    "EUR": "🇪🇺",
    "RUB": "🇷🇺",
}

CURRENCY_ORDER = ["USD", "EUR", "RUB"]


# ── Handler ───────────────────────────────────────────────────────────

@router.message(F.text.in_(["💱 Valyuta kursi", "💱 Currency Rates", "💱 Курсы валют"]))
async def show_currency_rates(message: Message):
    """Fetch and display exchange rates in the user's language."""
    lang = get_user_lang(message.from_user.id)

    try:
        rates = await get_currency_rates()

        if not rates:
            await message.answer(get_text(lang, "api_error"))
            return

        # Build formatted message
        lines = [get_text(lang, "currency_title")]

        for cur in CURRENCY_ORDER:
            flag = CURRENCY_FLAGS[cur]
            rate_value = rates[cur]
            # Format with thousands separator
            rate_str = f"{rate_value:,.2f}"
            lines.append(
                get_text(lang, "currency_row", flag=flag, from_cur=cur, rate=rate_str)
            )

        lines.append(
            get_text(lang, "currency_updated", time=rates["updated"])
        )

        await message.answer("\n".join(lines), parse_mode="HTML")

    except Exception as e:
        logger.error("Currency handler error: %s", e)
        await message.answer(get_text(lang, "api_error"))
