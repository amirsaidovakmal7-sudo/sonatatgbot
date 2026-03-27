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
    phone_number: Mapped[str] = mapped_column(nullable=False)
    password: Mapped[str] = mapped_column(nullable=False)
    name: Mapped[str] = mapped_column(nullable=False)



class Teacher(Base):
    __tablename__ = 'teachers'
    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    phone_number: Mapped[str] = mapped_column(nullable=False)
    name: Mapped[str] = mapped_column(nullable=False)



class User(Base):
    __tablename__ = 'users'
    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    tg_id: Mapped[int] = mapped_column(nullable=False)
    phone_number: Mapped[str] = mapped_column(nullable=False)
    name: Mapped[str] = mapped_column(nullable=False)


class UserLesson(Base):
    __tablename__ = 'user_lessons'
    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    user_number: Mapped[int] = mapped_column(ForeignKey('users.phone_number'))
    type: Mapped[str] = mapped_column(nullable=False)
    time: Mapped[str] = mapped_column(nullable=False)
    count: Mapped[int] = mapped_column(nullable=False)
    hour_diapozon: Mapped[int] = mapped_column()



class TeacherLesson(Base):
    __tablename__ = 'teacher_lessons'
    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    teacher_number: Mapped[int] = mapped_column(ForeignKey('teachers.phone_number'))
    type: Mapped[str] = mapped_column(nullable=False)
    time: Mapped[str] = mapped_column(nullable=False)
    count: Mapped[int] = mapped_column(nullable=False)

async def create_tables():
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)