from aiogram import Router, F, types

router = Router()
URL = "https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcQsQNmrWdvka_kIsl5EPb8GKlWOOT6rvHN4KaLmxSnZ7l2UxhBfegu5xRiG&s=10"
company_TEXT = """EVOS ® tez xizmat ko'rsatish restoranlari tarmog'i bir joyda turmaydi, siz uchun va siz bilan doimo o'sib boradi va rivojlanadi! Biz geografiyamizni kengaytiramiz va deyarli har oyda yangi filiallarni ochamiz.
Endi bizning tarmog'imizning O'zbekiston bo'ylab 50 dan ortiq filiali mavjud. Biz doimo jamoamizning bir qismi bo'lishni xohlaydigan va EVOS ® da o'z faoliyatini boshlashga tayyor bo'lgan dinamik va faol odamlarni qidiramiz.
EVOS ® –  bu ishonchli brenddir. EVOS ® da ishlash – barqaror daromad va martaba istiqbollari kafolati.
EVOS ® da o'z karyerangizni boshlang!"""

@router.message(F.text == "🏢 Kompaniya haqida")
async def company(message: types.Message):
    await message.answer_photo(photo=URL, caption=company_TEXT)