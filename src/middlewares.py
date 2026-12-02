import logging
from collections.abc import Awaitable, Callable
from typing import Any

from aiogram import BaseMiddleware
from aiogram.types import CallbackQuery, Message, TelegramObject

from constants import ALLOWED_USER_IDS

logger = logging.getLogger(__name__)


class AllowedUserMiddleware(BaseMiddleware):
    async def __call__(
        self,
        handler: Callable[[TelegramObject, dict[str, Any]], Awaitable[Any]],
        event: TelegramObject,
        data: dict[str, Any],
    ) -> Any:
        user = getattr(event, "from_user", None)
        if user is None or user.id in ALLOWED_USER_IDS:
            return await handler(event, data)

        logger.warning("Доступ запрещён пользователю %s", user.id)

        if isinstance(event, Message):
            await event.answer(
                "У вас нет доступа к этому боту. "
                f"Попросите владельца добавить ваш ID: {user.id}"
            )
        elif isinstance(event, CallbackQuery):
            await event.answer("У вас нет доступа к этому боту.", show_alert=True)

        return None
