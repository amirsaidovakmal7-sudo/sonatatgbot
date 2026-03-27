"""


1. Создание урока
2. Удаление урока
3. Получение урока
4. Проверка будет ли урок



"""


from database.engine import async_session
from database.models import TeacherLesson
from sqlalchemy import select


async def create_lesson(teacher_number, type, time, count, hoour_diapazon = 6):
    async with async_session() as session:
        lesson = await session.scalar(select(TeacherLesson).where(TeacherLesson.teacher_number == teacher_number))
        if not lesson:
            session.add(TeacherLesson(teacher_number=teacher_number, type=type, time=time, count=count, hoour_diapazon=hoour_diapazon))
            await session.commit()
            return True
        return False

async def delete_lesson(teacher_number):
    async with async_session() as session:
        lesson = await session.scalar(select(TeacherLesson).where(TeacherLesson.teacher_number == teacher_number))
        if lesson:
            session.delete(lesson)
            await session.commit()
            return True
        return False


async def get_lesson(teacher_number):
    async with async_session() as session:
        lesson = await session.scalar(select(TeacherLesson).where(TeacherLesson.teacher_number == teacher_number))
        if lesson:
            return lesson
        return False


async def check_lesson(teacher_number):
    async with async_session() as session:
        lesson = await session.scalar(select(TeacherLesson).where(TeacherLesson.teacher_number == teacher_number))
        if lesson:
            return True
        return False