# Обработчики команд и сообщений бота.

from aiogram import Router

from handlers import add_task, list_tasks, start

# Общий роутер: подключаем все обработчики
router = Router()
router.include_router(start.router)
router.include_router(add_task.router)
router.include_router(list_tasks.router)
