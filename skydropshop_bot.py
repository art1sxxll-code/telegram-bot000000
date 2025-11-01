import asyncio
import logging
from uuid import uuid4
from datetime import datetime
from typing import Dict, Any, List
from aiogram import Bot, Dispatcher, F, types
from aiogram.filters import Command
from aiogram.types import Message, CallbackQuery, InlineKeyboardButton, InlineKeyboardMarkup
import os

BOT_TOKEN = os.getenv("8395131446:AAHy9E43PcgoNrjHNuKw0ff1pgM4K6ZtHcQ")
OWNER_USERNAME = "tyxaye"
SUPPORT_LINK = "https://t.me/tyxaye"
REVIEWS_LINK = "https://t.me/SkyDropShop_reviews"
ADMIN_GROUP_ID = -1003174866624

bot = Bot(token=BOT_TOKEN, parse_mode="HTML")
dp = Dispatcher()

@dp.message(Command("start"))
async def start(message: Message):
    await message.answer("Привет! SkyDropShop бот запущен ✅")

async def main():
    logging.basicConfig(level=logging.INFO)
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())
