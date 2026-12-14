import os
import logging
from telegram import Update
from telegram.ext import (
    Application,
    CommandHandler,
    MessageHandler,
    ContextTypes,
    filters
)

TOKEN = os.getenv("BOT_TOKEN")

logging.basicConfig(level=logging.INFO)

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    welcome = (
        "🚀 WELCOME TO PLUTØ SAVE!\n\n"
        "Your all-in-one social media video downloader.\n\n"
        "📥 Send a supported video link to get started.\n\n"
        "⚡ Fast. Simple. Reliable."
    )
    await update.message.reply_text(welcome)

async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "📌 How to use PLUTØ SAVE:\n\n"
        "1. Copy a publicly accessible video link.\n"
        "2. Send it here.\n"
        "3. Follow the download instructions.\n\n"
        "Only download content you have permission to use."
    )

async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = update.message.text.strip()

    if text.startswith(("https://", "http://")):
        await update.message.reply_text(
            "🔗 Link received!\n\n"
            "Our download engine is being prepared."
        )
    else:
        await update.message.reply_text(
            "Please send a valid video link."
        )

def main():
    if not TOKEN:
        raise ValueError("BOT_TOKEN is missing!")

    app = Application.builder().token(TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("help", help_command))
    app.add_handler(
        MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message)
    )

    print("PLUTØ SAVE is running!")
    app.run_polling()

if __name__ == "__main__":
    main()
