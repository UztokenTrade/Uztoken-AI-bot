import os
import openai
from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, MessageHandler, filters, ContextTypes

# API kalitlar
BOT_TOKEN = os.getenv("BOT_TOKEN")  # BotFather'dan olingan token
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")  # OpenAI API kaliti

openai.api_key = OPENAI_API_KEY

# /start komandasi
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("👋 Assalomu alaykum! Men Uztoken AI assistant botman. Menga faqat kriptovalyuta haqida savollar ber.")

# Foydalanuvchi xabarlari
async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_message = update.message.text

    # Crypto bo'yicha filtr
    if "crypto" not in user_message.lower() and "bitcoin" not in user_message.lower() and "eth" not in user_message.lower():
        await update.message.reply_text("❌ Kechirasiz, men faqat kriptovalyuta haqida savollarga javob beraman.")
        return

    # OpenAI bilan javob olish
    response = openai.ChatCompletion.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "system", "content": "Sen kriptovalyuta bo‘yicha mutaxassissan. Savollarga qisqa, tushunarli va foydali javob ber."},
            {"role": "user", "content": user_message}
        ]
    )

    answer = response["choices"][0]["message"]["content"]
    await update.message.reply_text(answer)

# Botni ishga tushirish
def main():
    app = ApplicationBuilder().token(BOT_TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message))

    app.run_polling()

if __name__ == "__main__":
    main()
