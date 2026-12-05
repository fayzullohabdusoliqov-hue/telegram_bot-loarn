import asyncio
from aiogram import Bot, Dispatcher
from hundler import message_routers

TOKEN = "9180468893:AAEz0J7IYDITKN092ANuwua6mpyXj6NLRTA"
bot = Bot(token=TOKEN)
dp = Dispatcher()

async def main():
    handler_router = message_routers()
    dp.include_router(handler_router)

    await dp.start_polling(bot)
asyncio.run(main())