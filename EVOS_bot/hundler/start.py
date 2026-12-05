from aiogram import Router, types, F
from aiogram.filters import Command
from keyboard.default_keyboard import main_board

router = Router()
URL = "https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcQsQNmrWdvka_kIsl5EPb8GKlWOOT6rvHN4KaLmxSnZ7l2UxhBfegu5xRiG&s=10"
start_TEXT = """👋🏻  Здравствуйте! Я — бот-сайт компании EVOS. Спасибо за ваш интерес к нашей компании

🤖 С моей помощью вы сможете:
• Узнать больше о наших ценностях;
• Посмотреть актуальные вакансии;
• Легко заполнить анкету кандидата и стать частью нашей большой команды.

🔺 Добро пожаловать в EVOS!

------------------------------------

👋🏻  Assalomu alaykum! Men EVOS kompaniyasining bot-saytiman. Kompaniyamizga qiziqish bildirganingiz uchun rahmat

🤖 Mening yordamim bilan siz:
• qadriyatlarimiz haqida ko‘proq bilib olishingiz;
• aktual vakansiyalarni ko‘rishingiz;
• nomzod so‘rovnomasini osongina to‘ldirishingiz va katta jamoamizning bir qismiga aylanishingiz mumkin.

🔺 EVOSga xush kelibsiz!"""

@router.message(Command('start'))
async def start(message: types.Message):
    await message.answer_photo(photo=URL, caption=start_TEXT, reply_markup=main_board())

@router.message(F.text == "Ortga")
async def f(message: types.Message):
    await message.answer_photo(photo=URL, caption=start_TEXT, reply_markup=main_board())