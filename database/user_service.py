"""


1. Создание юзера по номеру
2. Удаление юзера по номеру
3. Получение юзера по номеру телефона
4. Проверка на наличие в бд




"""


from database.engine import async_session
from database.models import User
from sqlalchemy import select, update
from database.user_lesson_service import check_user_lesson_today


async def create_user(phone_number, chat_id = 1, tg_id = 1, lesson_amount = 1, role = 'Ученик'):
    async with async_session() as session:
        user = await session.scalar(select(User).where(User.phone_number == phone_number))
        if not user:
            session.add(User(phone_number=phone_number, chat_id = chat_id, tg_id=tg_id, lesson_amount=lesson_amount,
                             role=role))
            await session.commit()
            return True
        return False

async def delete_user(phone_number):
    async with async_session() as session:
        user = await session.scalar(select(User).where(User.phone_number == phone_number))
        if user:
            await session.delete(user)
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
        if user and user.tg_id == 1:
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



async def update_chat_id(phone_number, chat_id):
    async with async_session() as session:
        user = await session.scalar(select(User).where(User.phone_number == phone_number))
        if user and user.chat_id == 1:
            user.chat_id = chat_id
            await session.commit()
            return True
        return False




async def get_chat_id(phone_number):
    async with async_session() as session:
        user = await session.scalar(select(User).where(User.phone_number == phone_number))
        if user:
            return user.chat_id
        return False




async def get_all_users():
    async with async_session() as session:
        users = await session.execute(select(User).order_by(User.phone_number))
        result = []
        if users:
            sort = users.scalars().fetchall()
            for user in sort:
                user2 = user.id, user.tg_id, user.chat_id, user.phone_number
                result.append(user2)
            return result
        return False



async def get_user_number_by_id(tg_id):
    async with async_session() as session:
        user = await session.scalar(select(User).where(User.tg_id == tg_id))
        if user:
            return user.phone_number
        return False


async def update_user_lesson_amount(phone_number, new_lesson_amount):
    async with async_session() as session:
        user = await session.scalar(select(User).where(User.phone_number == phone_number))
        if user:
            user.lesson_amount = new_lesson_amount
            await session.commit()
            return True
        return False

async def delete_user_lesson_amount_by_today_lesson(phone_number, amount):
    async with async_session() as session:
        user = await session.scalar(select(User).where(User.phone_number == phone_number))
        if user:
            user.lesson_amount = user.lesson_amount - amount
            await session.commit()
            return True
        return False



# Функция для получения кол ва уроков в абонименте
async def get_user_amount(phone_number):
    async with async_session() as session:
        user = await session.scalar(select(User).where(User.phone_number == phone_number))
        if user:
            return user.lesson_amount
        return False