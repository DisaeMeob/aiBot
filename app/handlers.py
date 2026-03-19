from aiogram.filters import CommandStart
from aiogram.types import Message

from aiogram.fsm.state import State, StatesGroup
from aiogram.fsm.context import FSMContext
from aiogram.exceptions import TelegramBadRequest
from app import keyboards
from gemini_client import get_answer
from aiogram import F, Router

router = Router()

class GeminiResponse(StatesGroup):
    query = State()

@router.message(CommandStart())
async def start(msg: Message):
    await msg.answer('Приветствую, вы используете gemini', reply_markup=keyboards.main)

@router.message(F.text == 'Задать вопрос')
async def query_set(msg: Message, state: FSMContext):
    await state.set_state(GeminiResponse.query)
    await msg.reply('Ваш запрос:')

@router.message(GeminiResponse.query)
async def query_get(msg: Message, state: FSMContext):
    try:
        await state.update_data(query=msg.text)
        prompt = await state.get_data()
        answer = await get_answer(prompt['query'])
        await msg.answer(f'Ответ: {answer}', reply_markup=keyboards.main)
    except TelegramBadRequest:
        await msg.answer('Ваш запрос слишком длинный. Повторите попытку')
    except Exception as e:
        if '429' in str(e):
            await msg.reply('Превышен лимит запросов. Повторите позже')
            print(e)
        else:
            await msg.reply('Ошибка. Повторите еще раз')
    finally:
        await state.clear()

@router.message(F.text)
async def echo(msg: Message):
    await msg.reply('Воспользуйтесь предложенными опциями', reply_markup=keyboards.main)