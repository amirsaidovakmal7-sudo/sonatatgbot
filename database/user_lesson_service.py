"""


1. Создание урока для ученика
2. Удаление урока для ученика
3. Получение урока для ученика
4. Проверка на есть урок или нет
5. Проверка диапазона, и доставание урока в случае равенства диапазона в бд



"""


from database.engine import async_session
from database.models import UserLesson
from sqlalchemy import select
from datetime import timedelta


async def create_lesson(user_number, type, time, count, hoour_diapazon = 6):
    async with async_session() as session:
        lesson = await session.scalar(select(UserLesson).where(UserLesson.user_number == user_number))
        if not lesson:
            session.add(UserLesson(user_number=user_number, type=type, time=time, count=count, hoour_diapazon=hoour_diapazon))
            await session.commit()
            return True
        return False

async def delete_lesson(user_number):
    async with async_session() as session:
        lesson = await session.scalar(select(UserLesson).where(UserLesson.user_number == user_number))
        if lesson:
            session.delete(lesson)
            await session.commit()
            return True
        return False


async def get_lesson(user_number):
    async with async_session() as session:
        lesson = await session.scalar(select(UserLesson).where(UserLesson.user_number == user_number))
        if lesson:
            return lesson
        return False


async def check_lesson(user_number):
    async with async_session() as session:
        lesson = await session.scalar(select(UserLesson).where(UserLesson.user_number == user_number))
        if lesson:
            return True
        return False



async def check_diapazon(user_number, real_time):
    async with async_session() as session:
        lesson = await session.scalar(select(UserLesson).where(UserLesson.user_number == user_number))
        if lesson:
            diapazone = lesson.time - real_time
            hour_diapazone = timedelta(hours=lesson.hour_diapazone)
            if timedelta(0) < diapazone <= hour_diapazone:
                return lesson
            return False
        return False





