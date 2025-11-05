from aiogram import Router
from aiogram.filters import CommandStart, Command
from aiogram.types import Message, message


start_router = Router()


async def cmd_start(message: message):
    await message.answer_sticker('CAACAgIAAxkBAAIGNmgHhgNH7PsZMq6nR7OVCGKUVsAaAALYDwACSPJgSxX7xNp4dGuYNgQ')
    await message.anwer(
        text='Добро пожаловать в ExchangeRateBot, который поможет вам получить актуальный курс валют')