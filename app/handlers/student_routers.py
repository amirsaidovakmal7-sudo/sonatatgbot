from aiogram.filters import CommandStart, Command
from aiogram import F, Router
from aiogram.types import Message, CallbackQuery, ReplyKeyboardRemove
from app.handlers.handler import Role
from aiogram.fsm.state import StatesGroup, State
from aiogram.fsm.context import FSMContext
from app.keyboards.reply_buttons import get_user_number, user_commands, diapazones
from database.user_service import *
from database.user_lesson_service import *
import asyncio
import re



student_router = Router()



class RegStudent(StatesGroup):
    phone_number = State()

class GetAllStudentLesson(StatesGroup):
    phone_number = State()

class ChangeHourDiapazoneForUser(StatesGroup):
    hour = State()



@student_router.callback_query(F.data == 'student')
async def student_register(callback: CallbackQuery, state: FSMContext):
    await state.update_data(Role.role == 'Ученик')
    await state.set_state(RegStudent.phone_number)
    await callback.message.delete()
    await callback.message.answer('Добро пожаловать! Отправьте номер телефона для проверки вас в системе',
                                  reply_markup=get_user_number())




@student_router.message(RegStudent.phone_number)
async def reg_student_number(message: Message, state: FSMContext):
    if message.contact:
        await state.update_data(phone_number=message.contact.phone_number)
        data = await state.get_data()
        user_phone_number = data['phone_number']
        if re.match(r'998', data['phone_number'].strip()):
            phone_with_plus = '+' + data['phone_number'].strip()
            print(user_phone_number)
            user = await get_user(phone_with_plus)
            user_id = message.from_user.id
            chat_id = message.chat.id
            update_user_id = await update_tg_id(phone_with_plus, user_id)
            update_chats_id = await update_chat_id(phone_with_plus, chat_id)
            if user:
                user_phone_number = phone_with_plus
                print(user_phone_number)
                await state.clear()
                await message.answer('Вы есть в системе!')
                await message.answer('Выберите команду: ',
                                     reply_markup=user_commands())
            else:
                await state.clear()
                await message.answer('Похоже вас нет в системе')
        elif re.match(r'\+998', data['phone_number'].strip()):
            print(user_phone_number)
            user = await get_user(data['phone_number'])
            user_id = message.from_user.id
            chat_id = message.chat.id
            update_user_id = await update_tg_id(data['phone_number'], user_id)
            update_chats_id = await update_chat_id(data['phone_number'], chat_id)
            if user:
                user_phone_number = data['phone_number']
                print(user_phone_number)
                await state.clear()
                await message.answer('Вы есть в системе!')
                await message.answer('Выберите команду: ',
                                     reply_markup=user_commands())
            else:
                await state.clear()
                await message.answer('Похоже вас нет в системе')



@student_router.message(F.text == 'Посмотреть расписание уроков')
async def get_all_student_lesson_router(message: Message, state: FSMContext):
    user_id = message.from_user.id
    user_number = await get_user_number_by_id(user_id)
    lessons = await get_user_lesson_today(user_number)
    if lessons:
        await state.clear()
        for i in range(0, len(lessons)):
            await message.answer(f'ID: {lessons[i][0]} \n'
                                 f'Номер ученика: {lessons[i][1]}\n'
                                 f'Имя учителя: {lessons[i][2]}\n'
                                 f'Дата: {lessons[i][3]}\n'
                                 f'Начало урока: {lessons[i][4]}\n')
        await message.answer('Выберите команду: ', reply_markup=user_commands())
    elif not lessons:
        await state.clear()
        await message.answer('Что то пошло не так, возможно в расписании нет уроков')
        await message.answer('Выберите команду: ', reply_markup=user_commands())
    else:
        await state.clear()
        await message.answer('Что то пошло не так, попробуйте позже')
        await message.answer('Выберите команду: ', reply_markup=user_commands())



@student_router.message(F.text == 'Оповещение')
async def change_diapazone_router(message: Message, state: FSMContext):
    await state.set_state(ChangeHourDiapazoneForUser.hour)
    await message.answer('В этом боте вам будут приходить напоминания об уроке за несколько часов')
    await message.answer('Вывберите за сколько часов хотите получать напоминание',
                         reply_markup=diapazones())


@student_router.message(ChangeHourDiapazoneForUser.hour)
async def get_hours_user(message: Message, state: FSMContext):
    await state.update_data(hour=message.text)
    data = await state.get_data()
    if data['hour'] == '24' or data['hour'] == '12' or data['hour'] == '6':
        user_tg_id = message.from_user.id
        user_num = await get_user_number_by_id(user_tg_id)
        change = await change_hour_diapazone(user_num, int(data['hour']))
        if change:
            await state.clear()
            await message.answer('Кол-во часов успешно изменено',
                                 reply_markup=ReplyKeyboardRemove())
            await message.answer('Выберите команду:',
                                 reply_markup=user_commands())
        elif not change:
            await state.clear()
            await message.answer('Что то пошло не так, воможно такого урока не существует',
                                 reply_markup=ReplyKeyboardRemove())
            await message.answer('Выберите команду:',
                                 reply_markup=user_commands())
        else:
            await state.clear()
            await message.answer('Что то пошло не так, попробуйте позже',
                                 reply_markup=ReplyKeyboardRemove())
            await message.answer('Выберите команду:',
                                   reply_markup=user_commands())
    else:
        await message.answer('Неверные данные! Выберите по кнопке')





@student_router.message(F.text == 'Посмотреть кол-во уроков в абонименте')
async def get_all_student_lesson_amount_router(message: Message, state: FSMContext):
    user_id = message.from_user.id
    user_number = await get_user_number_by_id(user_id)
    lessons = await get_user_amount(user_number)
    if lessons:
        await state.clear()
        await message.answer(f'Количество уроков: {lessons}')
        await message.answer('Выберите команду: ', reply_markup=user_commands())
    elif not lessons:
        await state.clear()
        await message.answer('Что то пошло не так, возможно в расписании нет уроков')
        await message.answer('Выберите команду: ', reply_markup=user_commands())
    else:
        await state.clear()
        await message.answer('Что то пошло не так, попробуйте позже')
        await message.answer('Выберите команду: ', reply_markup=user_commands())







async def lesson_checker(bot):
    while True:
        user_numbers = await get_all_users()
        for user in range(0, len(user_numbers)):
            lessons = await get_user_lesson_if_it_started(user_numbers[user][3])
            user_tg_id = await get_user_id(user_numbers[user][3])
            for i in range(0, len(lessons)):
                await bot.send_message(chat_id=user_tg_id, text=f'У вас урок через {lessons[i][5]} часов!\n'
                                    f'ID: {lessons[i][0]} \n'
                                    f'Номер ученика: {lessons[i][1]}\n'
                                    f'Имя преподавателя: {lessons[i][2]}\n'
                                    f'Дата: {lessons[i][3]}\n'
                                    f'Начало урока: {lessons[i][4]}\n')
        await asyncio.sleep(60)

async def delete_lesson_if_finish():
    while True:
        await delete_user_lesson_if_it_finish()
        await asyncio.sleep(60)
