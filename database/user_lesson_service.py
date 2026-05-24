"""


1. Создание урока для ученика
2. Удаление урока для ученика
3. Получение урока для ученика
4. Проверка на есть урок или нет
5. Проверка диапазона, и доставание урока в случае равенства диапазона в бд



"""


from database.engine import async_session
from database.models import UserLesson, User
from sqlalchemy import select
from datetime import timedelta
from datetime import datetime


async def create_user_lesson(user_number, teacher_name, date, time_start, if_it_send = False, if_it_checked = False):
    async with async_session() as session:
        try:
            # Проверяем есть ли уже урок с этим номером в это время
            existing_lesson = await session.scalar(
                select(UserLesson).where(
                    UserLesson.user_number == user_number,
                    UserLesson.time_start == time_start,
                    UserLesson.date == date
                )
            )
            yesterday = (datetime.now().date() - timedelta(days=1)).strftime('%d.%m.%Y')
            two_days = (datetime.now().date() - timedelta(days=2)).strftime('%d.%m.%Y')
            three_days = (datetime.now().date() - timedelta(days=3)).strftime('%d.%m.%Y')
            four_days = (datetime.now().date() - timedelta(days=4)).strftime('%d.%m.%Y')
            five_days = (datetime.now().date() - timedelta(days=5)).strftime('%d.%m.%Y')
            six_days = (datetime.now().date() - timedelta(days=6)).strftime('%d.%m.%Y')
            seven_days = (datetime.now().date() - timedelta(days=7)).strftime('%d.%m.%Y')
            # Если урок уже есть — не создаём
            if existing_lesson:
                return False
            if date == yesterday or date == two_days or date == three_days or date == four_days or date == five_days or date == six_days or date == seven_days:
                return False
            # Ищем пользователя чтобы взять его hour_diapozone
            user_lesson = await session.scalar(
                select(UserLesson).where(UserLesson.user_number == user_number)
            )
            # Если у пользователя есть уроки — берём его hour_diapozone, иначе дефолт 6
            hour_diapozone = user_lesson.hour_diapozone if user_lesson else 6
            # Создаём урок
            session.add(UserLesson(
                user_number=user_number,
                teacher_name=teacher_name,
                date=date,
                time_start=time_start,
                hour_diapozone=hour_diapozone,
                if_it_send=if_it_send,
                if_it_checked=if_it_checked
            ))
            print('ПАРАША СОЗДАЕТСЯ')
            await session.commit()
            return True
        except Exception as e:
            print(f'Ошибка в создании {e}')
        return False






async def delete_user_lesson(user_number, id):
    async with async_session() as session:
        lesson = await session.scalar(select(UserLesson).where(UserLesson.user_number == user_number, UserLesson.id == id))
        if lesson:
            await session.delete(lesson)
            await session.commit()
            return True
        return False



async def get_all_user_lesson(user_number):
    async with async_session() as session:
        lessons = await session.execute(select(UserLesson).where(UserLesson.user_number == user_number))
        result = []
        if lessons:
            sort = lessons.scalars().fetchall()
            for lesson in sort:
                lesson2 = lesson.id, lesson.user_number, lesson.teacher_name, lesson.date, lesson.time_start
                result.append(lesson2)
            return result
        return False



async def check_user_lesson(user_number):
    async with async_session() as session:
        lesson = await session.scalar(select(UserLesson).where(UserLesson.user_number == user_number))
        if lesson:
            return True
        return False



async def get_user_lesson_if_it_started(users_nums):
    async with async_session() as session:
        lessons = await session.execute(select(UserLesson).where(UserLesson.user_number == users_nums))
        result = []
        result2 = []
        if lessons:
            sort = lessons.scalars().fetchall()
            for lesson in sort:
                lesson2 = lesson.id, lesson.user_number, lesson.teacher_name, lesson.date, lesson.time_start, lesson.hour_diapozone, lesson.if_it_send
                result.append(lesson2)
            for lessons3 in range(0, len(result)):
                date = datetime.strptime(result[lessons3][3], '%d.%m.%Y').date()
                time = datetime.strptime(result[lessons3][4], "%H:%M").time()
                lesson_datetime = datetime.combine(date, time)
                real_date = datetime.now()
                diapazone = lesson_datetime - real_date
                tomorrow = datetime.now().date() + timedelta(days=1)
                if date == datetime.now().date() and diapazone <= timedelta(hours=result[lessons3][5]) and result[lessons3][-1] == False:
                    one_lesson = await session.scalar(select(UserLesson).where(UserLesson.user_number == result[lessons3][1], UserLesson.id == result[lessons3][0]))
                    one_lesson.if_it_send = True
                    await session.commit()
                    result2.append(result[lessons3])
                elif date == tomorrow and diapazone <= timedelta(hours=result[lessons3][5]) and result[lessons3][-1] == False:
                    one_lesson = await session.scalar(select(UserLesson).where(UserLesson.user_number == result[lessons3][1], UserLesson.id == result[lessons3][0]))
                    one_lesson.if_it_send = True
                    await session.commit()
                    result2.append(result[lessons3])
                elif date != datetime.now().date() or date != tomorrow and diapazone >= timedelta(hours=result[lessons3][5]) and result[lessons3][-1] != False:
                    pass
            return result2
        return False


async def delete_user_lesson_if_it_finish():
    async with async_session() as session:
        try:
            lessons = await session.execute(select(UserLesson))
            result = []
            if lessons:
                sort = lessons.scalars().fetchall()
                for lesson in sort:
                    print(lesson)
                    yesterday = (datetime.now().date() - timedelta(days=1)).strftime('%d.%m.%Y')
                    two_days = (datetime.now().date() - timedelta(days=2)).strftime('%d.%m.%Y')
                    three_days = (datetime.now().date() - timedelta(days=3)).strftime('%d.%m.%Y')
                    four_days = (datetime.now().date() - timedelta(days=4)).strftime('%d.%m.%Y')
                    five_days = (datetime.now().date() - timedelta(days=5)).strftime('%d.%m.%Y')
                    six_days = (datetime.now().date() - timedelta(days=6)).strftime('%d.%m.%Y')
                    seven_days = (datetime.now().date() - timedelta(days=7)).strftime('%d.%m.%Y')
                    if lesson.date == yesterday or lesson.date == two_days or lesson.date == three_days or lesson.date == four_days or lesson.date == five_days or lesson.date == six_days or lesson.date == seven_days:
                        one_lesson = await session.scalar(select(UserLesson).where(UserLesson.id == lesson.id))
                        if one_lesson:
                            await session.delete(one_lesson)
                await session.commit()
                return True
            return False
        except Exception as e:
            print(f'Ошибка в удалении {e}')







async def check_user_lesson_today(user_number):
    async with async_session() as session:
        lessons = await session.execute(select(UserLesson).where(UserLesson.user_number == user_number))
        result = []
        result2 = []
        if lessons:
            sort = lessons.scalars().fetchall()
            for lesson in sort:
                lesson2 = [lesson.id, lesson.user_number, lesson.teacher_name, lesson.date, lesson.time_start, lesson.hour_diapozone, lesson.if_it_checked]
                result.append(lesson2)
            for lessons2 in range(0, len(result)):
                date = datetime.strptime(result[lessons2][3], '%d.%m.%Y').date()
                if date == datetime.now().date() and result[lessons2][-1] == False:
                    result2.append(result[lessons2])
                    one_lesson = await session.scalar(select(UserLesson).where(UserLesson.user_number == result[lessons2][1], UserLesson.id == result[lessons2][0]))
                    one_lesson.if_it_checked = True
                    await session.commit()
            return len(result2)
        return False


async def get_user_lesson_for_tomorrow(user_number):
    async with async_session() as session:
        lessons = await session.execute(select(UserLesson).where(UserLesson.user_number == user_number))
        result = []
        result2 = []
        if lessons:
            sort = lessons.scalars().fetchall()
            for lesson in sort:
                lesson2 = lesson.id, lesson.user_number, lesson.user_name, lesson.type, lesson.date, lesson.time_start, lesson.time_finish, lesson.hour_diapozone
                result.append(lesson2)
            for lessons2 in range(0, len(result)):
                date = datetime.strptime(result[lessons2][4], '%d.%m.%Y').date()
                new_date = datetime.now().date() + timedelta(days=1)
                if date == new_date:
                    result2.append(result[lessons2])
            return result2
        return False


async def get_user_lesson_for_week(user_number):
    async with async_session() as session:
        lessons = await session.execute(select(UserLesson).where(UserLesson.user_number == user_number))
        result = []
        result2 = []
        if lessons:
            sort = lessons.scalars().fetchall()
            for lesson in sort:
                lesson2 = lesson.id, lesson.user_number, lesson.user_name, lesson.type, lesson.date, lesson.time_start, lesson.time_finish, lesson.hour_diapozone, lesson.if_it_send
                result.append(lesson2)
            for lessons2 in range(0, len(result)):
                date = datetime.strptime(result[lessons2][4], '%d.%m.%Y').date()
                for i in range(1, 8):
                    new_date = datetime.now().date() + timedelta(days=i)
                    if date == new_date:
                        result2.append(result[lessons2])
            return result2
        return False








async def change_hour_diapazone(user_number, hours):
    async with async_session() as session:
        lessons = await session.execute(select(UserLesson).where(UserLesson.user_number == user_number))
        if lessons:
            sort = lessons.scalars().fetchall()
            for lesson in sort:
                lesson.hour_diapozone = hours
                await session.commit()
            return True
        return False





async def get_all_user_lesson_amount(user_number):
    async with async_session() as session:
        lessons = await session.execute(select(UserLesson).where(UserLesson.user_number == user_number))
        result = []
        if lessons:
            sort = lessons.scalars().fetchall()
            for lesson in sort:
                lesson2 = lesson.id, lesson.user_number, lesson.teacher_name, lesson.date, lesson.time_start
                result.append(lesson2)
            return len(result)
        return False


async def get_user_lesson_today(user_number):
    async with async_session() as session:
        lessons = await session.execute(select(UserLesson).where(UserLesson.user_number == user_number))
        result = []
        result2 = []
        if lessons:
            sort = lessons.scalars().fetchall()
            for lesson in sort:
                lesson2 = lesson.id, lesson.user_number, lesson.teacher_name, lesson.date, lesson.time_start, lesson.hour_diapozone
                result.append(lesson2)
            for lessons2 in range(0, len(result)):
                date = datetime.strptime(result[lessons2][3], '%d.%m.%Y').date()
                if date == datetime.now().date():
                    result2.append(result[lessons2])
            return result2
        return False
