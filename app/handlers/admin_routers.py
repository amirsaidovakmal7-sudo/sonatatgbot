from aiogram.filters import CommandStart, Command
from aiogram import F, Router
from aiogram.types import Message, CallbackQuery, ReplyKeyboardRemove
from database.admin_service import *
from aiogram.fsm.state import StatesGroup, State
from aiogram.fsm.context import FSMContext
from app.keyboards.reply_buttons import get_user_number
from app.handlers.handler import Role


admin_router = Router()


class Reg(StatesGroup):
    phone_number = State()
    password = State()



@admin_router.callback_query(F.data == 'admin')
async def admin_routers(callback: CallbackQuery, state: FSMContext):
    await callback.message.delete()
    await state.set_state(Reg.phone_number)
    await callback.message.answer('Добро пожаловать! Что бы войти в систему, отправьте свой номер телефона',
                                  reply_markup=get_user_number())



@admin_router.message(Reg.phone_number)
async def get_phone_number(message: Message, state: FSMContext):
    if message.contact:
        await state.update_data(phone_number=message.contact.phone_number)
        data = await state.get_data()
        print(data['phone_number'])
        if await get_admin(data['phone_number']):
            await state.set_state(Reg.password)
            await message.answer('Вы есть в системе! Что бы подтверлить личность, пожалуйста введите пароль',
                                 reply_markup=ReplyKeyboardRemove())
        else:
            await message.answer('Упс, вашего номера нет в системе')
    else:
        await message.answer('Номер отправлен некорректно! Отправьте по кнопке')



