import asyncio
import requests
from aiogram import Bot, Dispatcher, types, F
from aiogram.filters import Command

data = requests.get("https://v6.exchangerate-api.com/v6/306d6194bfc8bf4e3a79872a/pair/USD/UZS")
res = data.json()
conversion = res['conversion_rate']

TOKEN = "9297745143:AAGexqu2Tr6fdZhc2dVH6_qeWL3-uM9rThY"
bot = Bot(token=TOKEN)
dp = Dispatcher()

@dp.message(Command("start"))
async def start(message: types.Message):
    name = message.from_user.first_name
    await message.answer(text=f"Salom, {name}! /dollar ni bosing")

@dp.message(Command("dollar"))
async def dollar(message: types.Message):
    await message.answer(text=f"Hozirgi kunda do'llarni so'mga nisbati {conversion} so'm")

async def main():
    await dp.start_polling(bot)
asyncio.run(main())