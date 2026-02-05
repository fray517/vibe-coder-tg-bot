"""
Обработчики /list и /list_csv — вывод списка задач и выгрузка в CSV.
"""

import csv
import io
from datetime import datetime

from aiogram import Router
from aiogram.filters import Command
from aiogram.types import BufferedInputFile, Message

from bot.config import get_database_path
from database.db import get_all_tasks

router = Router()

# Заголовки для CSV (как в таблице + дополнительные колонки)
# В БД сейчас храним только id, text, user, created_at,
# поэтому статус и категория будут пустыми (их можно заполнить позже,
# когда появится логика работы со статусами и категориями).
CSV_HEADERS = ["id", "text", "user", "created_at", "status", "category"]


def format_task_line(row: tuple) -> str:
    """Одна строка в списке: id, дата, пользователь, текст."""
    task_id, text, user, created_at = row
    try:
        dt = datetime.fromisoformat(created_at)
        date_str = dt.strftime("%d.%m.%Y %H:%M")
    except ValueError:
        date_str = created_at
    return f"{task_id}. [{date_str}] @{user}: {text}"


@router.message(Command("list"))
async def cmd_list(message: Message) -> None:
    """
    /list — выводит все задачи списком в чат.
    """
    db_path = get_database_path()
    tasks = get_all_tasks(db_path)

    if not tasks:
        await message.answer("Пока нет задач. Добавьте первую: /add текст задачи")
        return

    lines = [format_task_line(row) for row in tasks]
    # Telegram ограничивает длину сообщения — отправляем частями при необходимости
    block = "\n".join(lines)
    if len(block) > 4000:
        for i in range(0, len(lines), 25):
            chunk = "\n".join(lines[i : i + 25])
            await message.answer(chunk)
    else:
        await message.answer(block)


@router.message(Command("list_csv"))
async def cmd_list_csv(message: Message) -> None:
    """
    /list_csv — формирует CSV с задачами и отправляет файлом пользователю.
    """
    db_path = get_database_path()
    tasks = get_all_tasks(db_path)

    if not tasks:
        await message.answer("Пока нет задач. Добавьте первую: /add текст задачи")
        return

    buffer = io.StringIO()
    writer = csv.writer(buffer)
    writer.writerow(CSV_HEADERS)

    # В БД пока нет колонок status и category, поэтому добавляем
    # для них пустые значения в CSV.
    for row in tasks:
        task_id, text, user, created_at = row
        writer.writerow([task_id, text, user, created_at, "", ""])
    buffer.seek(0)
    csv_bytes = buffer.getvalue().encode("utf-8-sig")  # BOM для Excel

    file = BufferedInputFile(csv_bytes, filename="tasks.csv")
    await message.answer_document(file, caption="Список задач (CSV).")
