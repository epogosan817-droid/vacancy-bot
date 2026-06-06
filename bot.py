import asyncio
from aiogram import Bot, Dispatcher, types
from aiogram.filters import Command
from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton

from config import TOKEN
from db import init_db, add_vacancy, get_vacancies
from api import fetch_vacancies


bot = Bot(token=TOKEN)
dp = Dispatcher()

init_db()

# 🎛️ КНОПКИ
keyboard = InlineKeyboardMarkup(inline_keyboard=[
    [
        InlineKeyboardButton(text="Python", callback_data="python"),
        InlineKeyboardButton(text="Backend", callback_data="backend"),
    ],
    [
        InlineKeyboardButton(text="Junior", callback_data="junior"),
        InlineKeyboardButton(text="DevOps", callback_data="devops"),
    ]
])


@dp.message(Command("start"))
async def start(message: types.Message):
    await message.answer(
        "Выбери направление 👇",
        reply_markup=keyboard
    )


# обработка кнопок
@dp.callback_query()
async def handle_callback(callback: types.CallbackQuery):
    keyword = callback.data

    vacancies = fetch_vacancies(keyword)

    for v in vacancies:
        add_vacancy(v["title"], v["company"], v["url"])

    saved = get_vacancies()

    text = f"🔎 Вакансии по запросу: {keyword}\n\n"

    for v in saved:
        text += f"{v[1]} | {v[2]}\n{v[3]}\n\n"

    await callback.message.answer(text)
    await callback.answer()


# старый текстовый ввод (оставим как запасной вариант)
@dp.message()
async def search(message: types.Message):
    keyword = message.text.lower()

    vacancies = fetch_vacancies(keyword)

    for v in vacancies:
        add_vacancy(v["title"], v["company"], v["url"])

    saved = get_vacancies()

    text = "🔎 Вакансии:\n\n"

    for v in saved:
        text += f"{v[1]} | {v[2]}\n{v[3]}\n\n"

    await message.answer(text)


async def main():
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())