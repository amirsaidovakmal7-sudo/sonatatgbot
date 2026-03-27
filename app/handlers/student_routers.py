from aiogram.filters import CommandStart, Command
from aiogram import F, Router
from aiogram.types import Message, CallbackQuery


student_router = Router()


@student_router.callback_query(F.data == 'student')
async def student_register(callback: CallbackQuery):
    await callback.answer('Вы выбрали роль Ученика')
    await callback.message.delete()
    await callback.message.answer('Вы ученик')