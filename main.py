import asyncio
import logging
from aiogram import Bot, Dispatcher
from database.models import create_tables
from app.handlers.handler import router
from app.handlers.admin_routers import admin_router
from app.handlers.teacher_routers import teacher_router
from app.handlers.student_routers import student_router




bot = Bot(token='8631808487:AAGeyvTFxE9bUaJ_ZL8GrfAUl7HoqKCLW5s')
dp = Dispatcher()


async def main():
    dp.include_router(router)
    dp.include_router(admin_router)
    dp.include_router(teacher_router)
    dp.include_router(student_router)
    await create_tables()
    await dp.start_polling(bot)


if __name__ == '__main__':
    logging.basicConfig(level=logging.INFO)
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        print('Exit')
