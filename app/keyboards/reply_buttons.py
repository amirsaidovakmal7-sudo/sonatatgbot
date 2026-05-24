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


def admin_commands():
    buttons = [
        [KeyboardButton(text='/create_admin')], [KeyboardButton(text='/delete_admin')],
        [KeyboardButton(text='/get_admin')],[KeyboardButton(text='/create_student')],
        [KeyboardButton(text='/delete_student')],[KeyboardButton(text='/get_student')],
        [KeyboardButton(text='/create_user_lesson')],[KeyboardButton(text='/delete_user_lesson')],
        [KeyboardButton(text='/get_user_lesson')],
    ]
    kb = ReplyKeyboardMarkup(resize_keyboard=True, keyboard=buttons)
    return kb





def choosing():
    buttons = [
        [KeyboardButton(text='Удалить 1 урок')], [KeyboardButton(text='Удалить все уроки')]
    ]
    kb = ReplyKeyboardMarkup(resize_keyboard=True, keyboard=buttons)
    return kb

def choosing2():
    buttons = [
        [KeyboardButton(text='Достать 1 урок')], [KeyboardButton(text='Достать все уроки')]
    ]
    kb = ReplyKeyboardMarkup(resize_keyboard=True, keyboard=buttons)
    return kb


def user_commands():
    buttons = [
        [KeyboardButton(text='Посмотреть расписание уроков')],
        [KeyboardButton(text='Оповещение')],
        [KeyboardButton(text='Посмотреть кол-во уроков в абонименте')]
    ]
    kb = ReplyKeyboardMarkup(resize_keyboard=True, keyboard=buttons)
    return kb


def diapazones():
    buttons = [
        [KeyboardButton(text='24')],
        [KeyboardButton(text='12')],
        [KeyboardButton(text='6')]

    ]
    kb = ReplyKeyboardMarkup(resize_keyboard=True, keyboard=buttons)
    return kb






