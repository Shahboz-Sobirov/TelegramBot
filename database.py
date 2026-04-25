"""
Simple JSON-based database for storing user preferences.
Stores user language preferences persistently.
"""

import json
import logging
from pathlib import Path
from typing import Optional

logger = logging.getLogger(__name__)

DB_FILE = Path(__file__).parent / "user_data.json"


def load_db() -> dict:
    """Load the database from JSON file."""
    if not DB_FILE.exists():
        return {}

    try:
        with open(DB_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    except Exception as e:
        logger.error(f"Failed to load database: {e}")
        return {}


def save_db(data: dict) -> None:
    """Save the database to JSON file."""
    try:
        with open(DB_FILE, "w", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False, indent=2)
    except Exception as e:
        logger.error(f"Failed to save database: {e}")


def get_user_language(user_id: int) -> Optional[str]:
    """Get user's preferred language."""
    db = load_db()
    return db.get(str(user_id), {}).get("language")


def set_user_language(user_id: int, lang: str) -> None:
    """Set user's preferred language."""
    db = load_db()

    if str(user_id) not in db:
        db[str(user_id)] = {}

    db[str(user_id)]["language"] = lang
    save_db(db)
