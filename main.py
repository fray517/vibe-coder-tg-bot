"""
Точка входа: запуск Telegram-бота для общих задач команды.

Перед запуском:
  1. Скопируй env.example в .env и укажи BOT_TOKEN.
  2. Активируй виртуальное окружение и установи зависимости:
     pip install -r requirements.txt

Запуск (PowerShell):
  python main.py
"""

import asyncio
import logging
import sys

from aiogram import Bot, Dispatcher
from aiogram.client.default import DefaultBotProperties
from aiogram.enums import ParseMode
from aiogram.fsm.storage.memory import MemoryStorage

from bot.config import get_database_path, get_token, load_env
from database.db import init_db
from handlers import router

# Логирование в консоль — удобно при отладке
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    stream=sys.stdout,
)
logger = logging.getLogger(__name__)


async def main() -> None:
    # Загружаем BOT_TOKEN и др. из .env
    load_env()
    token = get_token()
    db_path = get_database_path()

    # Создаём таблицу tasks при первом запуске
    init_db(db_path)
    logger.info("База данных инициализирована: %s", db_path)

    # FSM (состояния для /add) храним в памяти
    storage = MemoryStorage()
    dp = Dispatcher(storage=storage)
    dp.include_router(router)

    bot = Bot(
        token=token,
        default=DefaultBotProperties(parse_mode=ParseMode.HTML),
    )

    # Удаляем вебхук, если был — бот работает через long polling
    await bot.delete_webhook(drop_pending_updates=True)
    logger.info("Бот запущен (long poll). Остановка: Ctrl+C")
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())
