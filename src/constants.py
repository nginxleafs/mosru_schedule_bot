import os

from dotenv import load_dotenv

load_dotenv()


def required(key: str):
    value = os.getenv(key)
    if value is None:
        raise SystemExit(
            f"Environment variable {key} should be set in .env.\nCheck .env.example to see all required variables."
        )
    return value


MOS_TOKEN: str = required("MOS_TOKEN")
PROFILE_ID: int = int(required("PROFILE_ID"))
CONTINGENT_GUID: str = required("CONTINGENT_GUID")
BOT_TOKEN: str = required("BOT_TOKEN")


def parse_allowed_user_ids(value: str) -> set[int]:
    """Преобразует строку `123,456` из окружения в множество Telegram ID."""
    try:
        return {int(user_id.strip()) for user_id in value.split(",") if user_id.strip()}
    except ValueError as error:
        raise ValueError(
            "ALLOWED_USER_IDS должен содержать Telegram ID через запятую, "
            "например: 123456789,987654321"
        ) from error


ALLOWED_USER_IDS: set[int] = parse_allowed_user_ids(required("ALLOWED_USER_IDS"))
LOG_LEVEL: str = required("LOG_LEVEL")

DAYS = [
    "Понедельник",
    "Вторник",
    "Среда",
    "Четверг",
    "Пятница",
    "Суббота",
    "Воскресенье",
]
