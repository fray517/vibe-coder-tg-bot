"""
Работа с SQLite: создание таблицы tasks и операции с задачами.

Таблица: id (INTEGER PK), text (TEXT), user (TEXT), created_at (TEXT ISO).
Используется синхронный sqlite3 — для минимального примера без async.
"""

import sqlite3
from datetime import datetime
from typing import Any

# Тип для одной строки задачи: (id, text, user, created_at)
TaskRow = tuple[int, str, str, str]


def get_connection(db_path: str) -> sqlite3.Connection:
    """Открывает соединение с базой по пути db_path."""
    return sqlite3.connect(db_path)


def init_db(db_path: str) -> None:
    """
    Создаёт таблицу tasks, если её ещё нет.

    Вызывается при старте приложения (main.py).
    """
    conn = get_connection(db_path)
    try:
        conn.execute(
            """
            CREATE TABLE IF NOT EXISTS tasks (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                text TEXT NOT NULL,
                user TEXT NOT NULL,
                created_at TEXT NOT NULL
            )
            """
        )
        conn.commit()
    finally:
        conn.close()


def add_task(db_path: str, text: str, user: str) -> int:
    """
    Добавляет задачу в таблицу tasks.

    :param db_path: путь к файлу SQLite
    :param text: текст задачи
    :param user: имя/username того, кто добавил
    :return: id вставленной записи
    """
    conn = get_connection(db_path)
    try:
        cur = conn.execute(
            "INSERT INTO tasks (text, user, created_at) VALUES (?, ?, ?)",
            (text.strip(), user, datetime.utcnow().isoformat()),
        )
        conn.commit()
        return cur.lastrowid or 0
    finally:
        conn.close()


def get_all_tasks(db_path: str) -> list[TaskRow]:
    """
    Возвращает все задачи из таблицы, отсортированные по дате создания.

    :return: список кортежей (id, text, user, created_at)
    """
    conn = get_connection(db_path)
    try:
        cur = conn.execute(
            "SELECT id, text, user, created_at FROM tasks ORDER BY created_at"
        )
        return cur.fetchall()
    finally:
        conn.close()
