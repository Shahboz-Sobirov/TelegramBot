"""
Multilingual translation dictionary for the Telegram bot.
Supports: Uzbek (uz), English (en), Russian (ru).
"""

translations: dict[str, dict[str, str]] = {
    # ── O'zbekcha ─────────────────────────────────────────────────────
    "uz": {
        "welcome": (
            "👋 Xush kelibsiz!\n"
            "Til tanlandi: 🇺🇿 <b>O'zbekcha</b>\n\n"
            "Quyidagi tugmalardan birini tanlang:"
        ),
        "main_menu": "📋 Asosiy menyu:",
        "weather_btn": "🌤 Ob-havo",
        "currency_btn": "💱 Valyuta kursi",
        "lang_btn": "🌐 Tilni o'zgartirish",
        "back_btn": "🔙 Orqaga",
        "send_location_btn": "📍 Joylashuvni yuborish",
        "ask_city": "🏙 Shahar nomini yozing yoki 📍 joylashuvingizni yuboring:",
        "weather_result": (
            "🌤 <b>{city}</b> ob-havosi:\n\n"
            "🌡 Harorat: <b>{temp}°C</b>\n"
            "☁️ Holat: <b>{desc}</b>\n"
            "💧 Namlik: <b>{humidity}%</b>\n"
            "💨 Shamol tezligi: <b>{wind} m/s</b>"
        ),
        "city_not_found": "❌ Shahar topilmadi. Iltimos, to'g'ri nom kiriting yoki qayta urinib ko'ring.",
        "api_error": "⚠️ Xatolik yuz berdi. Iltimos, keyinroq qayta urinib ko'ring.",
        "network_error": "🌐 Tarmoq xatosi. Internet aloqangizni tekshiring.",
        "currency_title": "💱 <b>Valyuta kurslari:</b>\n",
        "currency_row": "  {flag} 1 {from_cur} = <b>{rate} UZS</b>",
        "currency_updated": "\n🕐 Yangilangan: {time}",
    },

    # ── English ───────────────────────────────────────────────────────
    "en": {
        "welcome": (
            "👋 Welcome!\n"
            "Language selected: 🇬🇧 <b>English</b>\n\n"
            "Choose an option below:"
        ),
        "main_menu": "📋 Main menu:",
        "weather_btn": "🌤 Weather",
        "currency_btn": "💱 Currency Rates",
        "lang_btn": "🌐 Change Language",
        "back_btn": "🔙 Back",
        "send_location_btn": "📍 Send Location",
        "ask_city": "🏙 Enter a city name or 📍 send your location:",
        "weather_result": (
            "🌤 Weather in <b>{city}</b>:\n\n"
            "🌡 Temperature: <b>{temp}°C</b>\n"
            "☁️ Condition: <b>{desc}</b>\n"
            "💧 Humidity: <b>{humidity}%</b>\n"
            "💨 Wind speed: <b>{wind} m/s</b>"
        ),
        "city_not_found": "❌ City not found. Please check the name and try again.",
        "api_error": "⚠️ An error occurred. Please try again later.",
        "network_error": "🌐 Network error. Please check your connection.",
        "currency_title": "💱 <b>Currency rates:</b>\n",
        "currency_row": "  {flag} 1 {from_cur} = <b>{rate} UZS</b>",
        "currency_updated": "\n🕐 Updated: {time}",
    },

    # ── Русский ───────────────────────────────────────────────────────
    "ru": {
        "welcome": (
            "👋 Добро пожаловать!\n"
            "Выбран язык: 🇷🇺 <b>Русский</b>\n\n"
            "Выберите опцию ниже:"
        ),
        "main_menu": "📋 Главное меню:",
        "weather_btn": "🌤 Погода",
        "currency_btn": "💱 Курсы валют",
        "lang_btn": "🌐 Сменить язык",
        "back_btn": "🔙 Назад",
        "send_location_btn": "📍 Отправить геолокацию",
        "ask_city": "🏙 Введите название города или 📍 отправьте свою геолокацию:",
        "weather_result": (
            "🌤 Погода в городе <b>{city}</b>:\n\n"
            "🌡 Температура: <b>{temp}°C</b>\n"
            "☁️ Состояние: <b>{desc}</b>\n"
            "💧 Влажность: <b>{humidity}%</b>\n"
            "💨 Скорость ветра: <b>{wind} м/с</b>"
        ),
        "city_not_found": "❌ Город не найден. Проверьте название и попробуйте снова.",
        "api_error": "⚠️ Произошла ошибка. Попробуйте позже.",
        "network_error": "🌐 Ошибка сети. Проверьте подключение к интернету.",
        "currency_title": "💱 <b>Курсы валют:</b>\n",
        "currency_row": "  {flag} 1 {from_cur} = <b>{rate} UZS</b>",
        "currency_updated": "\n🕐 Обновлено: {time}",
    },
}


def get_text(lang: str, key: str, **kwargs) -> str:
    """
    Retrieve a translated string by language code and key.
    Falls back to English if the language or key is not found.
    Supports keyword formatting: get_text("en", "weather_result", city="London", temp=15, ...)
    """
    lang_dict = translations.get(lang, translations["en"])
    text = lang_dict.get(key, translations["en"].get(key, key))
    if kwargs:
        try:
            text = text.format(**kwargs)
        except (KeyError, IndexError):
            pass
    return text
