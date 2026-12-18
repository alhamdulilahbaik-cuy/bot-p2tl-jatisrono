
import os
import logging

from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import (
    Application,
    CommandHandler,
    CallbackQueryHandler,
    ContextTypes,
)

logging.basicConfig(level=logging.INFO)

BOT_TOKEN = os.environ["BOT_TOKEN"]


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    keyboard = [
        [InlineKeyboardButton("KWH Turun 60%", callback_data="turun")],
        [InlineKeyboardButton("KWH Naik 60%", callback_data="naik")],
        [InlineKeyboardButton("KWH Nol", callback_data="nol")],
        [InlineKeyboardButton("Jam Nyala 600", callback_data="jam")],
    ]

    await update.message.reply_text(
        "MONITORING DLPD\n\nSilakan pilih laporan:",
        reply_markup=InlineKeyboardMarkup(keyboard),
    )


async def tombol(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()

    nama = {
        "turun": "KWH Turun 60%",
        "naik": "KWH Naik 60%",
        "nol": "KWH Nol",
        "jam": "Jam Nyala 600",
    }

    await query.message.reply_text(
        f"Permintaan {nama.get(query.data)} diterima.\n"
        "Koneksi data DLPD belum diaktifkan."
    )


def main():
    app = Application.builder().token(BOT_TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CallbackQueryHandler(tombol))
    app.run_polling()


if __name__ == "__main__":
    main()
