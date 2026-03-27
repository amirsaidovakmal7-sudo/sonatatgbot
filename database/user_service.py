"""


1. Создание юзера по номеру
2. Удаление юзера по номеру
3. Получение юзера по номеру телефона
4. Проверка на наличие в бд




"""


from database.engine import async_session
from database.models import User
from sqlalchemy import select, update


async def create_user(phone_number, name, tg_id = None):
    async with async_session() as session:
        user = await session.scalar(select(User).where(User.phone_number == phone_number))
        if not user:
            session.add(User(phone_number=phone_number, name=name, tg_id=tg_id))
            await session.commit()
            return True
        return False

async def delete_user(phone_number):
    async with async_session() as session:
        user = await session.scalar(select(User).where(User.phone_number == phone_number))
        if user:
            session.delete(user)
            await session.commit()
            return True
        return False

async def get_user(phone_number):
    async with async_session() as session:
        user = await session.scalar(select(User).where(User.phone_number == phone_number))
        if user:
            return user
        return False


async def check_user(phone_number):
    async with async_session() as session:
        user = await session.scalar(select(User).where(User.phone_number == phone_number))
        if user:
            return True
        return False


async def update_tg_id(phone_number, tg_id):
    async with async_session() as session:
        user = await session.scalar(select(User).where(User.phone_number == phone_number))
        if user and user.tg_id is None:
            user.tg_id = tg_id
            await session.commit()
            return True
        return False


async def get_user_id(phone_number):
    async with async_session() as session:
        user = await session.scalar(select(User).where(User.phone_number == phone_number))
        if user:
            return user.tg_id
        return False



