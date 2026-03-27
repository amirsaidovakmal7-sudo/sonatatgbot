from aiogram.types import InlineKeyboardButton, InlineKeyboardMarkup
from aiogram.utils.keyboard import InlineKeyboardBuilder



def choose_role() -> InlineKeyboardMarkup:
    kb = InlineKeyboardBuilder()
    kb.button(text='Админ', callback_data='admin')
    kb.button(text='Учитель', callback_data='teacher')
    kb.button(text='Ученик', callback_data='student')
    kb.adjust(3)
    return kb.as_markup()




