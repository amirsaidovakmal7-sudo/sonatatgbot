from aiogram.filters import CommandStart, Command
from aiogram import F, Router
from aiogram.types import Message, CallbackQuery


teacher_router = Router()


@teacher_router.callback_query(F.data == 'teacher')
async def teacher_register(callback: CallbackQuery):
    await callback.answer('Вы выбрали роль Учителя')
    await callback.message.delete()
    await callback.message.answer('Вы учитель')