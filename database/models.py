"""

Admin
id
tg_id
phone_number
password



Teacher
id
tg_id
phone_number



User
id
tg_id
phone_number


"""


from sqlalchemy.orm import Mapped, mapped_column
from database.engine import Base, engine
from sqlalchemy import BigInteger, ForeignKey



class Admin(Base):
    __tablename__ = 'admins'
    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    phone_number: Mapped[str] = mapped_column(nullable=False, unique=True)
    password: Mapped[str] = mapped_column(nullable=False)
    name: Mapped[str] = mapped_column(nullable=False)
    role: Mapped[str] = mapped_column()





class User(Base):
    __tablename__ = 'users'
    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    tg_id: Mapped[int] = mapped_column(nullable=False)
    chat_id: Mapped[int] = mapped_column(nullable=False)
    phone_number: Mapped[str] = mapped_column(nullable=False, unique=True)
    lesson_amount: Mapped[int] = mapped_column(nullable=False)
    role: Mapped[str] = mapped_column()



class UserLesson(Base):
    __tablename__ = 'user_lessons'
    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    user_number: Mapped[int] = mapped_column(ForeignKey('users.phone_number'))
    teacher_name: Mapped[str] = mapped_column(nullable=False)
    date: Mapped[str] = mapped_column(nullable=False)
    time_start: Mapped[str] = mapped_column(nullable=False)
    hour_diapozone: Mapped[int] = mapped_column()
    if_it_send: Mapped[bool] = mapped_column(nullable=False)
    if_it_checked: Mapped[bool] = mapped_column(nullable=False)





async def create_tables():
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
        print("СОЗДАНИЕ ТАБЛИЦ ВЫЗВАЛОСЬ")