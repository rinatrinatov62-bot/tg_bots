from aiogram import Bot, Dispatcher, F
from aiogram.types import Message, ReplyKeyboardMarkup, KeyboardButton
from aiogram.filters import CommandStart
import asyncio

bot = Bot(token='8546032699:AAG2EuF2BNQamyAjcigMeLKiXOaa7twCKpw')
dp = Dispatcher()

@dp.message(CommandStart())
async def cmd_start(message: Message):
    await message.answer("Бот запущен")

@dp.message(Command("name"))
async def cmd_name(message: Message):
    await message.answer("Моё имя: Startum Bot")