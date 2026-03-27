from aiogram.types import ReplyKeyboardMarkup, KeyboardButton
from aiogram.utils.keyboard import ReplyKeyboardBuilder



def get_user_number():
    buttons = [
        [
            KeyboardButton(text='Отправить номер телефона ☎️', request_contact=True)
        ]
    ]
    kb = ReplyKeyboardMarkup(resize_keyboard=True, keyboard=buttons)
    return kb



