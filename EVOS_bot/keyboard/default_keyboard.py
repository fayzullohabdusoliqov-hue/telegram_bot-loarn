from aiogram.types import KeyboardButton, ReplyKeyboardMarkup

def main_board():
    btn1 = KeyboardButton(text="🏢 Kompaniya haqida")
    btn2 = KeyboardButton(text="💼 Bo'sh ish o'rinlar")
    btn3 = KeyboardButton(text="Menyu")
    btn4 = KeyboardButton(text="🗣 Yangiliklar")
    btn5 = KeyboardButton(text="🇺🇿/🇷🇺 Til")

    rmk = ReplyKeyboardMarkup(keyboard=[
        [btn1],
        [btn2],
        [btn3, btn4],
        [btn5]
    ], resize_keyboard=True)

    return rmk
def bosh_board():
    btn1 = KeyboardButton(text="Toshkent")
    btn2 = KeyboardButton(text="Toshkent viloyati")
    btn3 = KeyboardButton(text="Qo'qon")
    btn4 = KeyboardButton(text="Navoiy")
    btn5 = KeyboardButton(text="Ortga")

    rmk = ReplyKeyboardMarkup(keyboard=[
        [btn1, btn3],
        [btn2, btn4],
        [btn5]
    ], resize_keyboard=True)

    return rmk
def languages_board():
    btn1 = KeyboardButton(text="🇺🇿 O'zbek tili")
    btn2 = KeyboardButton(text="🇷🇺 Rus tili")
    btn3 = KeyboardButton(text="Ortga")

    rmk = ReplyKeyboardMarkup(keyboard=[
        [btn1, btn2],
        [btn3]
    ], resize_keyboard=True)

    return rmk