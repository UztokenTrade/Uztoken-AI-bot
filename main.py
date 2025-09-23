import os
import logging
from aiogram import Bot, Dispatcher, types
from aiogram.types import Message
from aiogram.utils import executor
import openai

# Tokenlarni .env dan olish
BOT_TOKEN = os.getenv("BOT_TOKEN")
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")

# Log
logging.basicConfig(level=logging.INFO)

# Bot va dispatcher
bot = Bot(token=BOT_TOKEN)
dp = Dispatcher(bot)

# OpenAI sozlash
openai.api_key = OPENAI_API_KEY

@dp.message_handler(commands=["start"])
async def start_command(message: Message):
    await message.answer("Assalomu alaykum! Men Uztoken AI yordamchi botman 🤖\nSavollaringizni yozing, javob beraman.")

@dp.message_handler()
async def ai_answer(message: Message):
    try:
        response = openai.Completion.create(
            engine="text-davinci-003",
            prompt=message.text,
            max_tokens=200,
            temperature=0.7
        )
        answer = response.choices[0].text.strip()
        await message.answer(answer)
    except Exception as e:
        await message.answer("❌ Xatolik yuz berdi. Keyinroq urinib ko‘ring.")

if __name__ == "__main__":
    executor.start_polling(dp, skip_updates=True)
