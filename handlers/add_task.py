"""
Обработчик команды /add — добавление задачи в общий список.

Вариант 1: /add текст задачи — задача добавляется сразу.
Вариант 2: /add без текста — бот просит написать задачу следующим сообщением.
"""

from aiogram import Router, F
from aiogram.filters import Command
from aiogram.fsm.context import FSMContext
from aiogram.fsm.state import State, StatesGroup
from aiogram.types import Message

from bot.config import get_database_path
from database.db import add_task as db_add_task

router = Router()


class AddTaskStates(StatesGroup):
    """Состояния при добавлении задачи (если пользователь отправил только /add)."""
    waiting_text = State()


@router.message(Command("add"), F.text.len() > 4)
async def cmd_add_with_text(message: Message) -> None:
    """
    /add уже содержит текст задачи (например: /add Купить молоко).
    Всё после "/add " сохраняем как текст задачи.
    """
    # Убираем "/add " — остаётся только текст задачи
    text = message.text.split(maxsplit=1)[1].strip()
    if not text:
        await message.answer("Напишите текст задачи после команды: /add ваш текст")
        return

    user_name = message.from_user.username or message.from_user.full_name or "unknown"
    db_path = get_database_path()
    task_id = db_add_task(db_path, text, user_name)
    await message.answer(f"Задача #{task_id} добавлена.")


@router.message(Command("add"))
async def cmd_add_no_text(message: Message, state: FSMContext) -> None:
    """
    Пользователь отправил только /add — просим написать задачу следующим сообщением.
    """
    await state.set_state(AddTaskStates.waiting_text)
    await message.answer("Напишите текст задачи:")


@router.message(AddTaskStates.waiting_text, F.text)
async def add_task_from_state(message: Message, state: FSMContext) -> None:
    """
    Получили текст задачи после запроса «Напишите текст задачи».
    Сохраняем в БД и сбрасываем состояние.
    """
    text = message.text.strip()
    if not text:
        await message.answer("Текст не должен быть пустым. Напишите задачу ещё раз.")
        return

    user_name = message.from_user.username or message.from_user.full_name or "unknown"
    db_path = get_database_path()
    task_id = db_add_task(db_path, text, user_name)
    await state.clear()
    await message.answer(f"Задача #{task_id} добавлена.")
