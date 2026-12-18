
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
WEBHOOK_SECRET = os.environ["WEBHOOK_SECRET"]
RENDER_URL = os.environ["RENDER_EXTERNAL_URL"].rstrip("/")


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


async def laporan(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "Permintaan diterima.\n"
        "Koneksi data Monitoring DLPD belum diaktifkan."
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
        f"Permintaan {nama.get(query.data, 'laporan')} diterima.\n"
        "Koneksi data Monitoring DLPD belum diaktifkan."
    )


def main():
    app = Application.builder().token(BOT_TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("kwh_turun", laporan))
    app.add_handler(CommandHandler("kwh_naik", laporan))
    app.add_handler(CommandHandler("kwh_nol", laporan))
    app.add_handler(CommandHandler("jam_nyala", laporan))
    app.add_handler(CallbackQueryHandler(tombol))

    app.run_webhook(
        listen="0.0.0.0",
        port=int(os.environ.get("PORT", 10000)),
        url_path="webhook",
        webhook_url=f"{RENDER_URL}/webhook",
        secret_token=WEBHOOK_SECRET,
    )


if __name__ == "__main__":
    main()
    
