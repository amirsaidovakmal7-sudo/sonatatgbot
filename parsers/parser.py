import gspread
from google.oauth2.service_account import Credentials
import os
import re
from database.user_lesson_service import create_user_lesson
from database.user_service import *
import asyncio
import schedule
import time
from config import GOOGLE_SHEET_KEY, GOOGLE_SHEET_LINK
scopes = [
    "https://www.googleapis.com/auth/spreadsheets",
    "https://www.googleapis.com/auth/drive",
]


BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


credentials = Credentials.from_service_account_file(os.path.join(BASE_DIR, 'credentials.json'), scopes=scopes)


gc = gspread.authorize(credentials)


sh = gc.open_by_url(GOOGLE_SHEET_LINK)


worksheet = sh.get_worksheet(0)





async def parse(data):
    current_dates = {}
    current_teachers = {}
    current_time = None

    def get_date_for_column(col_idx):
        closest = None
        for date_col in sorted(current_dates.keys()):
            if date_col <= col_idx:
                closest = date_col
            else:
                break
        return current_dates[closest] if closest is not None else None

    def clean_teacher_name(name):
        name = re.sub(r'\d{2}:\d{2}\s*-\s*\d{2}:\d{2}', '', name)
        name = re.sub(r'[^\w\s]', '', name)
        name = ' '.join(name.split())
        return name.strip()

    for row in data:
        cell = row[1].strip()

        if re.match(r'\d{2}\.\d{2}\.\d{4}', cell):
            current_dates = {}
            current_teachers = {}
            for idx, val in enumerate(row):
                if re.match(r'\d{2}\.\d{2}\.\d{4}', val.strip()):
                    current_dates[idx] = val.strip()

        elif cell == 'Время':
            for idx, val in enumerate(row):
                if idx == 0:
                    continue
                if val.strip() and val.strip() != 'Время' and not re.match(r'\d{2}:\d{2}', val.strip()):
                    current_teachers[idx] = clean_teacher_name(val)

        elif re.match(r'\d{2}:\d{2}', cell):
            current_time = cell
            for idx, phone_number in enumerate(row):
                if re.match(r'998', phone_number.strip()):
                    phone_with_plus = '+' + phone_number.strip()
                    date = get_date_for_column(idx)
                    teacher = current_teachers.get(idx)
                    if date and teacher:
                        await create_user_lesson(
                            user_number=phone_with_plus,
                            teacher_name=teacher,
                            date=date,
                            time_start=current_time
                        )
                    else:
                        print(f'Не найдена дата или учитель для колонки {idx}')


async def parse_database_sheet():
    sheet = gc.open_by_key(GOOGLE_SHEET_KEY).worksheet('База данных')
    data = sheet.get_all_values()

    for row in data[1:]:  # пропускаем строку с заголовками
        phone = row[0].strip()
        lessons_count = row[1].strip()

        if not phone or not lessons_count:
            continue

        if lessons_count.isdigit():
            phone_with_plus = '+' + phone  # добавляем плюс
            await update_user_lesson_amount(
                phone_number=phone_with_plus,
                new_lesson_amount=int(lessons_count)
            )
            check = await check_user_lesson_today(phone_with_plus)
            if check:
                await delete_user_lesson_amount_by_today_lesson(
                    phone_number=phone_with_plus,
                    amount=check
                )
                get_amount = await get_user_amount(phone_with_plus)
                for i, row in enumerate(data):
                    if row[0].strip() and '+' + row[0].strip() == phone_with_plus:
                        sheet.update_cell(i + 1, 2, get_amount)
                        break








async def parse_tables():
    while True:
        data = worksheet.get_all_values()
        await parse(data)
        await parse_database_sheet()
        await asyncio.sleep(60)




def clean_teacher_name(name):
    # убираем время вида 16:00-22:00 или 14:00- 22:00
    name = re.sub(r'\d{2}:\d{2}\s*-\s*\d{2}:\d{2}', '', name)
    # убираем эмодзи
    name = re.sub(r'[^\w\s]', '', name)
    # убираем лишние пробелы
    name = ' '.join(name.split())
    return name.strip()





