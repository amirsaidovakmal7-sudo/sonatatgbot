import asyncio
import logging
from aiogram import Bot, Dispatcher
from database.models import create_tables
from app.handlers.handler import router
from app.handlers.admin_routers import admin_router
from app.handlers.student_routers import student_router, delete_lesson_if_finish
from app.handlers.student_routers import lesson_checker
from parsers.parser import parse_tables
from config import BOT_TOKEN




bot = Bot(token=BOT_TOKEN)
dp = Dispatcher()


async def main():
    dp.include_router(router)
    dp.include_router(admin_router)
    dp.include_router(student_router)
    asyncio.create_task(lesson_checker(bot))
    asyncio.create_task(delete_lesson_if_finish())
    asyncio.create_task(parse_tables())
    await create_tables()
    await dp.start_polling(bot)


if __name__ == '__main__':
    logging.basicConfig(level=logging.INFO)
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        print('Exit')
