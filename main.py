from telegram import Update
from telegram.ext import Application, MessageHandler, ContextTypes, filters
import os

TOKEN = os.getenv("8947826137:AAH-mZW-LPWzwxHe03N IHUR4Sg-73VHDUWE")

async def reply(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if update.message and update.message.text:
        text = update.message.text.lower().strip()

        if text == "@john_smith":
            await update.message.reply_text("Master is sleeping")

app = Application.builder().token(TOKEN).build()
app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, reply))
app.run_polling()
