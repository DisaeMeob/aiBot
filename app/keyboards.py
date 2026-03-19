from aiogram.types import ReplyKeyboardMarkup,KeyboardButton

main = ReplyKeyboardMarkup(keyboard=[
    [KeyboardButton(text='Задать вопрос')]
], resize_keyboard=True, input_field_placeholder='Выберите')