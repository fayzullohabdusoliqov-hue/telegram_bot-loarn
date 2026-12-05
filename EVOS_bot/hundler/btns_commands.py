from aiogram import Router, types, F
from keyboard.default_keyboard import bosh_board, languages_board

router = Router()
news_TEXT = """Kompaniya yangiliklari
Aksiya
Yangi filiallar
Yangi tortlar va h"""

@router.message(F.text == "💼 Bo'sh ish o'rinlar")
async def bosh(message: types.Message):
    await message.answer(text="EVOS jamoasiga qo'shiling!")
    await message.answer(text="📍 Shaharni tanlang.", reply_markup=bosh_board())

@router.message(F.text == "Menyu")
async def m(message: types.Message):
    await message.answer(text="Evos saytiga o'tish!")
    await message.answer(text="Instagram|Telegram|Facebook")

@router.message(F.text == "🗣 Yangiliklar")
async def y(message: types.Message):
    await message.answer(text=news_TEXT)

@router.message(F.text == "🇺🇿/🇷🇺 Til")
async def til(message: types.Message):
    await message.answer(text="tilni o'zgartiring", reply_markup=languages_board())