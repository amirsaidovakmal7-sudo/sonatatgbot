"""

1. Создание админа
2. Удаление админа
3. Получение админа
4. Проверка пароля админа



"""



from database.engine import async_session
from database.models import Admin
from sqlalchemy import select
import asyncio



async def create_admin(phone_number, password, name, role='Админ'):
    async with async_session() as session:
        admin = await session.scalar(select(Admin).where(Admin.phone_number == phone_number))
        if not admin:
            session.add(Admin(phone_number=phone_number, password=password, name=name, role=role))
            await session.commit()
            return True
        return False


async def delete_admin(phone_number):
    async with async_session() as session:
        admin = await session.scalar(select(Admin).where(Admin.phone_number == phone_number))
        if admin:
            await session.delete(admin)
            await session.commit()
            return True
        return False



async def get_admin(phone_number):
    async with async_session() as session:
        admin = await session.scalar(select(Admin).where(Admin.phone_number == phone_number))
        if admin:
            return admin
        return False




async def check_admin_password(phone_number, password):
    async with async_session() as session:
        admin_password = await session.scalar(select(Admin.password).where(Admin.phone_number == phone_number))
        if admin_password == password:
            return True
        return False



async def check_admin(phone_number):
    async with async_session() as session:
        admin = await session.scalar(select(Admin).where(Admin.phone_number == phone_number))
        if admin:
            return True
        return False


