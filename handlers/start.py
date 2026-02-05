"""
Обработчик команды /start — приветствие пользователя.
"""

from aiogram import Router
from aiogram.filters import CommandStart
from aiogram.types import Message

router = Router()


@router.message(CommandStart())
async def cmd_start(message: Message) -> None:
    """
    На команду /start отправляем приветствие и краткий список команд.
    """
    await message.answer(
        "Привет! Я бот для общих задач команды.\n\n"
        "Команды:\n"
        "/add — добавить задачу\n"
        "/list — показать все задачи\n"
        "/list_csv — получить список задач файлом CSV"
    )
