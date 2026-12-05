import asyncio
import requests
from aiogram import Bot, Dispatcher, types, F
from aiogram.filters import Command

data = requests.get("https://api.open-meteo.com/v1/forecast?latitude=41.31&longitude=69.28&current=temperature_2m,relative_humidity_2m,wind_speed_10m&timezone=Asia%2FTashkent")
res = data.json()
print(res)

TOKEN = "9297745143:AAGexqu2Tr6fdZhc2dVH6_qeWL3-uM9rThY"
bot = Bot(token=TOKEN)
dp = Dispatcher()

@dp.message(Command("start"))
async def start(message: types.Message):
    await message.answer(text="Bugungi ob-havo ma'lumotlari:"
                              f"{res['current']['time']} vaqtida"
                              f"{res['current']['temperature_2m']}C harorat")

async def main():
    await dp.start_polling(bot)
asyncio.run(main())