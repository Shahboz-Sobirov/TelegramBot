"""
Start & language selection handlers.
Manages /start command, language switching, and the main menu.
"""

from aiogram import Router, F
from aiogram.filters import CommandStart
from aiogram.types import (
    Message,
    CallbackQuery,
    InlineKeyboardMarkup,
    InlineKeyboardButton,
    ReplyKeyboardMarkup,
    KeyboardButton,
    ReplyKeyboardRemove,
)
from aiogram.fsm.context import FSMContext

from locales.translations import get_text
from database import get_user_language, set_user_language

router = Router()


def get_user_lang(user_id: int) -> str:
    """Return the stored language for a user, default 'en'."""
    lang = get_user_language(user_id)
    return lang if lang else "en"


# ── Keyboard builders ────────────────────────────────────────────────

def lang_selection_kb() -> InlineKeyboardMarkup:
    """Inline keyboard for language selection."""
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [InlineKeyboardButton(text="🇺🇿 O'zbekcha", callback_data="lang_uz")],
            [InlineKeyboardButton(text="🇬🇧 English", callback_data="lang_en")],
            [InlineKeyboardButton(text="🇷🇺 Русский", callback_data="lang_ru")],
        ]
    )


def main_menu_kb(lang: str) -> ReplyKeyboardMarkup:
    """Reply keyboard for the main menu, localized."""
    return ReplyKeyboardMarkup(
        keyboard=[
            [
                KeyboardButton(text=get_text(lang, "weather_btn")),
                KeyboardButton(text=get_text(lang, "currency_btn")),
            ],
            [
                KeyboardButton(text=get_text(lang, "lang_btn")),
            ],
        ],
        resize_keyboard=True,
    )


# ── Handlers ─────────────────────────────────────────────────────────

@router.message(CommandStart())
async def cmd_start(message: Message, state: FSMContext):
    """Handle /start – show language selection."""
    await state.clear()
    await message.answer(
        "🌐 Tilni tanlang / Choose language / Выберите язык:",
        reply_markup=lang_selection_kb(),
    )


@router.callback_query(F.data.startswith("lang_"))
async def process_language_selection(callback: CallbackQuery, state: FSMContext):
    """Handle language selection callback."""
    lang = callback.data.split("_")[1]
    set_user_language(callback.from_user.id, lang)
    await state.clear()

    # Remove the inline keyboard from the original message
    await callback.message.edit_reply_markup(reply_markup=None)

    # Send welcome with main menu
    await callback.message.answer(
        get_text(lang, "welcome"),
        parse_mode="HTML",
        reply_markup=main_menu_kb(lang),
    )
    await callback.answer()


@router.message(
    F.text.in_([
        "🌐 Tilni o'zgartirish",
        "🌐 Change Language",
        "🌐 Сменить язык",
    ])
)
async def change_language(message: Message, state: FSMContext):
    """Handle language change button press."""
    await state.clear()
    await message.answer(
        "🌐 Tilni tanlang / Choose language / Выберите язык:",
        reply_markup=lang_selection_kb(),
    )
