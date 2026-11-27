import os, asyncio
from aiogram import Bot, Dispatcher, types
from aiogram.filters import CommandStart
from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton, WebAppInfo

bot = Bot(os.getenv("TOKEN"))
dp = Dispatcher()

@dp.message(CommandStart())
async def start(m: types.Message):
    kb = InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="▶️ YouTube", web_app=WebAppInfo(url="https://m.youtube.com"))],
        [InlineKeyboardButton(text="📸 Instagram", web_app=WebAppInfo(url="https://www.instagram.com"))],
    ])
    await m.answer("Tanlang:", reply_markup=kb)

async def main():
    await dp.start_polling(bot)

asyncio.run(main())