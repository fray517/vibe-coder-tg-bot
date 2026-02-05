# Пакет работы с базой данных (SQLite, таблица tasks).

from database.db import (
    add_task,
    get_all_tasks,
    init_db,
)

__all__ = [
    "init_db",
    "add_task",
    "get_all_tasks",
]
