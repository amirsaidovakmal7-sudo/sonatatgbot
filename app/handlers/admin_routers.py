from aiogram.dispatcher.middlewares import data
from aiogram.filters import Command
from aiogram import F, Router
from aiogram.types import Message, CallbackQuery, ReplyKeyboardRemove
from database.admin_service import *
from aiogram.fsm.state import StatesGroup, State
from aiogram.fsm.context import FSMContext
from app.keyboards.reply_buttons import get_user_number, admin_commands, choosing, choosing2
import asyncio
from app.handlers.handler import Role
from database.user_service import *
from database.user_lesson_service import *

admin_router = Router()


class RegAdmin(StatesGroup):
    phone_number = State()
    password = State()


class CreateAdmin(StatesGroup):
    phone_number = State()
    password = State()
    name = State()



class DeleteAdmin(StatesGroup):
    phone_number = State()


class GetAdmin(StatesGroup):
    phone_number = State()



class CreateStudent(StatesGroup):
    phone_number = State()
    name = State()


class DeleteStudent(StatesGroup):
    phone_number = State()


class GetStudent(StatesGroup):
    phone_number = State()






class GetTeacherOneLesson(StatesGroup):
    phone_number = State()
    id = State()
    choice = State()


class CreateUserLesson(StatesGroup):
    phone_number = State()
    teacher_name = State()
    date = State()
    time_start = State()


class GetUserLesson(StatesGroup):
    phone_number = State()

class DeleteUserLesson(StatesGroup):
    phone_number = State()
    id = State()

@admin_router.callback_query(F.data == 'admin', Role.role)
async def admin_routers(callback: CallbackQuery, state: FSMContext):
    await callback.message.delete()
    await state.update_data(role="admin")
    await state.set_state(RegAdmin.phone_number)
    await callback.message.answer('Добро пожаловать! Что бы войти в систему, отправьте свой номер телефона',
                                  reply_markup=get_user_number())



@admin_router.message(RegAdmin.phone_number)
async def get_phone_number(message: Message, state: FSMContext):
    if message.contact:
        await state.update_data(phone_number=message.contact.phone_number)
        data = await state.get_data()
        print(data['phone_number'])
        if await check_admin(data['phone_number']):
            await state.set_state(RegAdmin.password)
            await message.answer('Вы есть в системе! Что бы подтверлить личность, пожалуйста введите пароль',
                                 reply_markup=ReplyKeyboardRemove())
        else:
            await message.answer('Упс, вашего номера нет в системе')
    else:
        await message.answer('Номер отправлен некорректно! Отправьте по кнопке')


@admin_router.message(RegAdmin.password)
async def check_password(message: Message, state: FSMContext):
    if message:
        await state.update_data(password=message.text)
        data = await state.get_data()
        if await check_admin_password(data['phone_number'], data['password']):
            await state.clear()
            await message.answer("Пароль верный, добро пожаловать!", reply_markup=admin_commands())
        else:
            await message.answer("Пароль неверный! Попробуйте еще раз")




@admin_router.message(Command('create_admin'))
async def create_admin_router(message: Message, state: FSMContext):
    await state.set_state(CreateAdmin.phone_number)
    await message.answer('Отправьте номер телефона нового админа как в скобках без пробелов(998...)',
                         reply_markup=ReplyKeyboardRemove())



@admin_router.message(CreateAdmin.phone_number)
async def create_phone_number_admin(message: Message, state: FSMContext):
    await state.update_data(phone_number=message.text)
    data = await state.get_data()
    check = await check_admin(data['phone_number'])
    if check:
        await message.answer('Похоже, такой админ уже существует')
        await message.answer('Выберите команду: ', reply_markup=admin_commands())
    if not check:
        await state.set_state(CreateAdmin.password)
        await message.answer('Задайте новому админу пароль')


@admin_router.message(CreateAdmin.password)
async def create_admin_password(message: Message, state: FSMContext):
    await state.update_data(password=message.text)
    await state.set_state(CreateAdmin.name)
    await message.answer('Введите имя админа')



@admin_router.message(CreateAdmin.name)
async def create_admin_name(message: Message, state: FSMContext):
    await state.update_data(name=message.text)
    data = await state.get_data()
    check = check_admin(data['phone_number'])
    if check:
        new_admin = await create_admin(data['phone_number'], data['password'], data['name'])
        if new_admin:
            await state.clear()
            await message.answer('Админ успешно создан')
            await message.answer('Выберите команду: ', reply_markup=admin_commands())
        elif not new_admin:
            await state.clear()
            await message.answer('Что то пошло не так, попробуйте позже')
            await message.answer('Выберите команду: ', reply_markup=admin_commands())
    else:
        await state.clear()
        await message.answer('Что то пошло не так, возможно такой админ уже существует')
        await message.answer('Выберите команду', reply_markup=admin_commands())


@admin_router.message(Command('delete_admin'))
async def delete_admin_router(message: Message, state: FSMContext):
    await state.set_state(DeleteAdmin.phone_number)
    await message.answer('Для удаления отправьте номер телефона админа как в скобках без пробелов(998...)',
                         reply_markup=ReplyKeyboardRemove())




@admin_router.message(DeleteAdmin.phone_number)
async def delete_admin_phone_number(message: Message, state: FSMContext):
    await state.update_data(phone_number=message.text)
    data = await state.get_data()
    if await check_admin(data['phone_number']):
        delete_admin_number = await delete_admin(data['phone_number'])
        if delete_admin_number:
            await state.clear()
            await message.answer('Админ был успешно удален')
            await message.answer('Выберите команду: ', reply_markup=admin_commands())
        elif not delete_admin_number:
            await state.clear()
            await message.answer('Что то пошло не так, попробуйте еще раз')
            await message.answer('Выберите команду: ', reply_markup=admin_commands())
    else:
        await state.clear()
        await message.answer('Такого админа не существует')
        await message.answer('Выберите команду: ', reply_markup=admin_commands())





@admin_router.message(Command('get_admin'))
async def get_admin_router(message: Message, state: FSMContext):
    await state.set_state(GetAdmin.phone_number)
    await message.answer('Для получения админа введите его номер телефона как в скобках без пробелов(998...)',
                         reply_markup=ReplyKeyboardRemove())



@admin_router.message(GetAdmin.phone_number)
async def get_admin_number(message: Message, state: FSMContext):
    await state.update_data(phone_number=message.text)
    data = await state.get_data()
    admin = await get_admin(data['phone_number'])
    if admin:
        await state.clear()
        await message.answer(f'Админ найден! \n'
                             f'Имя админа:  {admin.name} \n\n'
                             f'Номер телеофона:  {admin.phone_number}')
        await message.answer('Выберите команду: ', reply_markup=admin_commands())
    elif not admin:
        await state.clear()
        await message.answer('Что то пошло не так, возможно такого админа не существует')
        await message.answer('Выберите команду: ', reply_markup=admin_commands())
    else:
        await state.clear()
        await message.answer('Что то пошло не так, попробуйте позже')
        await message.answer('Выберите команду: ', reply_markup=admin_commands())





@admin_router.message(Command('create_student'))
async def create_student_number(message: Message, state: FSMContext):
    await state.set_state(CreateStudent.phone_number)
    await message.answer('Введите номер ученика как в скобках без пробелов(+998...)',
                         reply_markup=ReplyKeyboardRemove())




@admin_router.message(CreateStudent.phone_number)
async def create_student_name(message: Message, state: FSMContext):
    await state.update_data(phone_number=message.text)
    data = await state.get_data()
    new_student = await create_user(data['phone_number'])
    if new_student:
        await state.clear()
        await message.answer('Студент был успешно создан')
        await message.answer('Выберите команду: ', reply_markup=admin_commands())
    elif not new_student:
        await state.clear()
        await message.answer('Что то пошло не так, возможно такой студент существует')
        await message.answer('Выберите команду:', reply_markup=admin_commands())
    else:
        await state.clear()
        await message.answer('Что то пошло не так, попробуйте позже')
        await message.answer('Выберите команду: ', reply_markup=admin_commands())


@admin_router.message(Command('delete_student'))
async def delete_student_router(message: Message, state: FSMContext):
    await state.set_state(DeleteStudent.phone_number)
    await message.answer('Для удаления отправьте номер телефона ученика как в скобках без пробелов(+998...)',
                         reply_markup=ReplyKeyboardRemove())



@admin_router.message(DeleteStudent.phone_number)
async def delete_student_number(message: Message, state: FSMContext):
    await state.update_data(phone_number=message.text)
    data = await state.get_data()
    delete = await delete_user(data['phone_number'])
    if delete:
        await state.clear()
        await message.answer('Ученик был успешно удален')
        await message.answer('Выберите команду: ', reply_markup=admin_commands())
    elif not delete:
        await state.clear()
        await message.answer('Что то пошло не так, возможно такого ученика не существует')
        await message.answer('Выберите команду: ', reply_markup=admin_commands())
    else:
        await state.clear()
        await message.answer('Что то пошло не так, попробуйте позже')
        await message.answer('Выберите команду: ', reply_markup=admin_commands())



@admin_router.message(Command('get_student'))
async def get_teacher_router(message: Message, state: FSMContext):
    await state.set_state(GetStudent.phone_number)
    await message.answer('Для получения ученика введите его номер телефона как в скобках без пробелов(+998...)',
                         reply_markup=ReplyKeyboardRemove())



@admin_router.message(GetStudent.phone_number)
async def get_teacher_number(message: Message, state: FSMContext):
    await state.update_data(phone_number=message.text)
    data = await state.get_data()
    student = await get_user(data['phone_number'])
    if student:
        await state.clear()
        await message.answer(f'Ученик найден! \n'
                             f'Имя ученика:  {student.name} \n\n'
                             f'Номер телеофона:  {student.phone_number}')
        await message.answer('Выберите команду: ', reply_markup=admin_commands())
    elif not student:
        await state.clear()
        await message.answer('Что то пошло не так, возможно такого учителя не существует')
        await message.answer('Выберите команду: ', reply_markup=admin_commands())
    else:
        await state.clear()
        await message.answer('Что то пошло не так, попробуйте позже')
        await message.answer('Выберите команду: ', reply_markup=admin_commands())





@admin_router.message(Command('create_user_lesson'))
async def create_user_lesson_router(message: Message, state: FSMContext):
    await state.set_state(CreateUserLesson.phone_number)
    await message.answer('Введите номер телефона ученика которому зададим урок'
                         'как в скобках без пробелов(+998...)', reply_markup=ReplyKeyboardRemove())


@admin_router.message(CreateUserLesson.phone_number)
async def create_user_lesson_number(message: Message, state: FSMContext):
    await state.update_data(phone_number=message.text)
    await state.set_state(CreateUserLesson.teacher_name)
    await message.answer('Отлично, теперь отправьте имя учителя')



@admin_router.message(CreateUserLesson.teacher_name)
async def create_user_lesson_type(message: Message, state: FSMContext):
    await state.update_data(teacher_name=message.text)
    await state.set_state(CreateUserLesson.date)
    await message.answer('Напишите дату урока (Пример: 01.04.2026)')


@admin_router.message(CreateUserLesson.date)
async def create_user_lesson_date(message: Message, state: FSMContext):
    await state.update_data(date=message.text)
    await state.set_state(CreateUserLesson.time_start)
    await message.answer('Напишите начало урока (Пример: 17:00)')


@admin_router.message(CreateUserLesson.time_start)
async def create_user_lesson_time_finish(message: Message, state: FSMContext):
    await state.update_data(time_finish=message.text)
    data = await state.get_data()
    lesson = await create_user_lesson(data['phone_number'], data['teacher_name'], data['date'], data['time_start'])
    if lesson:
        await state.clear()
        await message.answer('Урок ученика успешно создан!')
        await message.answer('Выберите команду: ', reply_markup=admin_commands())
    elif not lesson:
        await state.clear()
        await message.answer('Что то пошло не так, возможно такой урок существует')
        await message.answer('Выберите команду: ', reply_markup=admin_commands())
    else:
        await state.clear()
        await message.answer('Что то пошло не так, попробуйте позже')
        await message.answer('Выберите команду: ', reply_markup=admin_commands())



@admin_router.message(Command('delete_user_lesson'))
async def delete_user_lesson_router(message: Message, state: FSMContext):
    await state.set_state(DeleteUserLesson.phone_number)
    await message.answer('Для удаления введите номер телефона ученика к которому приписан урок'
                         'как в скобках без пробелов(+998...)', reply_markup=ReplyKeyboardRemove())


@admin_router.message(DeleteUserLesson.phone_number)
async def delete_user_lesson_number(message: Message, state: FSMContext):
    await state.update_data(phone_number=message.text)
    data = await state.get_data()
    await state.set_state(DeleteUserLesson.id)
    lessons = await get_all_user_lesson(data['phone_number'])
    if lessons:
        for i in range(0, len(lessons)):
            await message.answer(f'ID: {lessons[i][0]} \n'
                                 f'Номер учителя: {lessons[i][1]}\n'
                                 f'Имя учителя: {lessons[i][2]}\n'
                                 f'Дата: {lessons[i][3]}\n'
                                 f'Начало урока: {lessons[i][4]}\n')
        await message.answer('Введите айди урока который хотите удалить')
    elif not lessons:
        await state.clear()
        await message.answer('Что то пошло не так, возможно такого урока не существует')
        await message.answer('Выберите команду: ', reply_markup=admin_commands())
    else:
        await state.clear()
        await message.answer('Что то пошло не так, Попробуйте позже')
        await message.answer('Выберите команду: ', reply_markup=admin_commands())


@admin_router.message(DeleteUserLesson.id)
async def delete_user_lesson_id(message: Message, state: FSMContext):
    await state.update_data(id=message.text)
    data = await state.get_data()
    lesson = await delete_user_lesson(data['phone_number'], data['id'])
    if lesson:
        await state.clear()
        await message.answer('Урок успешно удален')
        await message.answer('Выберите команду', reply_markup=admin_commands())
    elif not lesson:
        await state.clear()
        await message.answer('Что то пошло не так, возможно такого урока не существует')
        await message.answer('Выберите команду: ', reply_markup=admin_commands())
    else:
        await state.clear()
        await message.answer('Что то пошло не так, попробуйте позже')
        await message.answer('Выберите команду:', reply_markup=admin_commands())





@admin_router.message(Command('get_user_lesson'))
async def get_user_lesson_router(message: Message, state: FSMContext):
    await state.set_state(GetUserLesson.phone_number)
    await message.answer('Для получения урока отправьте номер телефона ученика к которому приписан урок'
                         'как в скобках без пробелов(+998...)', reply_markup=ReplyKeyboardRemove())

@admin_router.message(GetUserLesson.phone_number)
async def get_user_lesson_number(message: Message, state: FSMContext):
    await state.update_data(phone_number=message.text)
    data = await state.get_data()
    lessons = await get_all_user_lesson(data['phone_number'])
    if lessons:
        await state.clear()
        for i in range(0, len(lessons)):
            await message.answer(f'ID: {lessons[i][0]} \n'
                                 f'Номер учителя: {lessons[i][1]}\n'
                                 f'Имя учителя: {lessons[i][2]}\n'
                                 f'Дата: {lessons[i][3]}\n'
                                 f'Начало урока: {lessons[i][4]}\n')
        await message.answer('Выберите команду', reply_markup=admin_commands())
    elif not lessons:
        await state.clear()
        await message.answer('Что то пошло не так, возможно такого урока не существует')
        await message.answer('Выберите команду: ', reply_markup=admin_commands())
    else:
        await state.clear()
        await message.answer('Что то пошло не так, Попробуйте позже')
        await message.answer('Выберите команду: ', reply_markup=admin_commands())