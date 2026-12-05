import asyncio
from aiogram import Bot, Dispatcher, types, F
from aiogram.filters import Command

TOKEN = "9297745143:AAGexqu2Tr6fdZhc2dVH6_qeWL3-uM9rThY"
API_KEY = "306d6194bfc8bf4e3a79872a"
bot = Bot(token=TOKEN)
dp = Dispatcher()

@dp.message(Command("start"))
async def start(message: types.Message):
    name = message.from_user.first_name
    await message.answer(text=f"Salom, {name}! No'meringizni kiriting:")

@dp.message(F.text.startswith("+998"))
async def tel(message: types.Message):
    await message.answer(f"https://t.me/{message.text}")

async def main():
    await dp.start_polling(bot)
asyncio.run(main())