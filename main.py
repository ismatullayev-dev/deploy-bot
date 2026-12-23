import asyncio
import os

from aiogram import Bot, Dispatcher
from aiogram.filters import CommandStart
from aiogram.types import Message
from dotenv import load_dotenv

load_dotenv()
BOT_TOKEN = os.getenv("BOT_TOKEN")

dp = Dispatcher()


@dp.message(CommandStart())
async def start(message: Message):
    await message.answer(f"Salom, {message.from_user.full_name}!")


async def main():
    bot = Bot(token=BOT_TOKEN)
    await dp.start_polling(bot)


asyncio.run(main())
