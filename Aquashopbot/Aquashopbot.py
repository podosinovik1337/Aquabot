import asyncio
from aiogram import Bot, Dispatcher, F
from aiogram.types import Message, ReplyKeyboardMarkup, KeyboardButton
from aiogram.filters import CommandStart

TOKEN = "8659228644:AAEW6cnx5vJPHndZ-kUBm3AvIuIo4HrB2fo"

bot = Bot(token=TOKEN)
dp = Dispatcher()

# 📱 КНОПКИ (интерфейс)
kb = ReplyKeyboardMarkup(
    keyboard=[
        [KeyboardButton(text="🐟 Рыбы"), KeyboardButton(text="🌿 Растения")],
        [KeyboardButton(text="🛒 Корзина"), KeyboardButton(text="📞 Контакты")]
    ],
    resize_keyboard=True
)

# 🚀 старт
@dp.message(CommandStart())
async def start(message: Message):
    await message.answer("Добро пожаловать в магазин 🐠", reply_markup=kb)

# 🧠 обработка кнопок
@dp.message(F.text == "🐟 Рыбы")
async def fish(message: Message):
    await message.answer("У нас есть: гуппи, неоны, скалярии")

@dp.message(F.text == "🌿 Растения")
async def plants(message: Message):
    await message.answer("Растения: анубиас, криптокорина")

@dp.message(F.text == "🛒 Корзина")
async def cart(message: Message):
    await message.answer("Корзина пока пустая")

@dp.message(F.text == "📞 Контакты")
async def contacts(message: Message):
    await message.answer("Пиши сюда: @yourusername")

# ❗ если не понял текст
@dp.message()
async def other(message: Message):
    await message.answer("Нажми кнопку снизу 👇")

async def main():
    print("Бот запущен")
    await dp.start_polling(bot)

asyncio.run(main())