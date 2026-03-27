from aiogram.filters import CommandStart
from aiogram import Router
from aiogram.types import Message
from app.keyboards.inline_buttons import choose_role
from aiogram.fsm.state import StatesGroup, State
from aiogram.fsm.context import FSMContext



class Role(StatesGroup):
    role = State()


router = Router()



@router.message(CommandStart)
async def start(message: Message, state: FSMContext):
    await state.set_state(Role.role)
    await message.answer(text='Добро пожаловать в нашу школу! Выберите роль:', reply_markup=choose_role())

