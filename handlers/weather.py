"""
Weather feature handlers.
Manages the weather query flow using FSM (Finite State Machine).
"""

import logging

from aiogram import Router, F
from aiogram.types import Message, ReplyKeyboardMarkup, KeyboardButton
from aiogram.fsm.context import FSMContext
from aiogram.fsm.state import State, StatesGroup

from handlers.start import get_user_lang, main_menu_kb
from locales.translations import get_text
from services.weather import get_weather_by_city, get_weather_by_location

logger = logging.getLogger(__name__)
router = Router()


# ── FSM States ────────────────────────────────────────────────────────

class WeatherStates(StatesGroup):
    waiting_for_city = State()


# ── Keyboard builder ─────────────────────────────────────────────────

def weather_input_kb(lang: str) -> ReplyKeyboardMarkup:
    """Reply keyboard shown while waiting for city / location input."""
    return ReplyKeyboardMarkup(
        keyboard=[
            [
                KeyboardButton(
                    text=get_text(lang, "send_location_btn"),
                    request_location=True,
                ),
            ],
            [
                KeyboardButton(text=get_text(lang, "back_btn")),
            ],
        ],
        resize_keyboard=True,
    )


# ── Map bot lang code → OpenWeather lang code ────────────────────────
OW_LANG_MAP = {"uz": "uz", "en": "en", "ru": "ru"}


# ── Handlers ─────────────────────────────────────────────────────────

@router.message(F.text.in_(["🌤 Ob-havo", "🌤 Weather", "🌤 Погода"]))
async def weather_start(message: Message, state: FSMContext):
    """User tapped the Weather button – ask for city or location."""
    lang = get_user_lang(message.from_user.id)
    await message.answer(
        get_text(lang, "ask_city"),
        reply_markup=weather_input_kb(lang),
    )
    await state.set_state(WeatherStates.waiting_for_city)


@router.message(WeatherStates.waiting_for_city, F.location | F.venue)
async def weather_by_location(message: Message, state: FSMContext):
    """User sent their location – fetch weather by coordinates."""
    lang = get_user_lang(message.from_user.id)
    ow_lang = OW_LANG_MAP.get(lang, "en")

    try:
        loc = message.location or message.venue.location
        result = await get_weather_by_location(
            lat=loc.latitude,
            lon=loc.longitude,
            lang=ow_lang,
        )
        if result:
            await message.answer(
                get_text(lang, "weather_result", **result),
                parse_mode="HTML",
                reply_markup=main_menu_kb(lang),
            )
        else:
            await message.answer(
                get_text(lang, "api_error"),
                reply_markup=main_menu_kb(lang),
            )
    except Exception as e:
        logger.error("Weather location error: %s", e)
        await message.answer(
            get_text(lang, "api_error"),
            reply_markup=main_menu_kb(lang),
        )

    await state.clear()


@router.message(WeatherStates.waiting_for_city, F.text)
async def weather_by_city(message: Message, state: FSMContext):
    """User typed a city name – fetch weather or handle back."""
    lang = get_user_lang(message.from_user.id)

    # ── Handle "Back" button ──────────────────────────────────────
    if message.text == get_text(lang, "back_btn"):
        await message.answer(
            get_text(lang, "main_menu"),
            reply_markup=main_menu_kb(lang),
        )
        await state.clear()
        return

    # ── Fetch weather by city name ────────────────────────────────
    ow_lang = OW_LANG_MAP.get(lang, "en")
    city_input = message.text.strip()

    try:
        result = await get_weather_by_city(city_input, lang=ow_lang)

        if result:
            await message.answer(
                get_text(lang, "weather_result", **result),
                parse_mode="HTML",
                reply_markup=main_menu_kb(lang),
            )
            await state.clear()
        else:
            # City not found – let user retry without leaving the state
            await message.answer(get_text(lang, "city_not_found"))

    except Exception as e:
        logger.error("Weather city error: %s", e)
        await message.answer(
            get_text(lang, "api_error"),
            reply_markup=main_menu_kb(lang),
        )
        await state.clear()
