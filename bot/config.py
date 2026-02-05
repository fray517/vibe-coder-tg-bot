"""
Загрузка переменных окружения из .env и конфигурация бота.

Используется функция load_env() — вызывай её в main.py до создания бота,
чтобы BOT_TOKEN и другие переменные были доступны.
"""

import os
from pathlib import Path

from dotenv import load_dotenv


def load_env() -> None:
    """
    Загружает переменные из файла .env в окружение процесса.

    Файл ищется в корне проекта. После вызова можно читать
    os.environ["BOT_TOKEN"] и т.д.
    """
    env_path = Path(__file__).resolve().parent.parent / ".env"
    load_dotenv(dotenv_path=env_path)


def get_token() -> str:
    """Возвращает токен бота из окружения."""
    token = os.environ.get("BOT_TOKEN")
    if not token:
        raise ValueError(
            "BOT_TOKEN не задан. Добавьте его в .env (см. env.example)."
        )
    return token


def get_database_path() -> str:
    """
    Путь к файлу SQLite. По умолчанию — tasks.db в корне проекта.
    """
    return os.environ.get("DATABASE_PATH", "tasks.db")
