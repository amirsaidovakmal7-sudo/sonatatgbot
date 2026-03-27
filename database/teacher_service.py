"""


1. Создание учителя
2. Удаление учителя
3. Получение учителя
4. Проверка учителя по номеру




"""


from database.models import Teacher
from database.engine import async_session
from sqlalchemy import select



async def create_teacher(phone_number, name):
    async with async_session() as session:
        teacher = await session.scalar(select(Teacher).where(Teacher.phone_number == phone_number))
        if not teacher:
            session.add(Teacher(phone_number=phone_number, name=name))
            await session.commit()
            return True
        return False


async def delete_teacher(phone_number):
    async with async_session() as session:
        teacher = await session.scalar(select(Teacher).where(Teacher.phone_number == phone_number))
        if teacher:
            session.delete(teacher)
            await session.commit()
            return True
        return False


async def get_teacher(phone_number):
    async with async_session() as session:
        teacher = await session.scalar(select(Teacher).where(Teacher.phone_number == phone_number))
        if teacher:
            return teacher
        return False


async def check_teacher_number(phone_number):
    async with async_session() as session:
        teacher = await session.scalar(select(Teacher).where(Teacher.phone_number == phone_number))
        if teacher:
            return True
        return False

    