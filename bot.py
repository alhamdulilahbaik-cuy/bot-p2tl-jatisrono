
import os
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import (
    Application,
    CommandHandler,
    ContextTypes,
)

TOKEN = os.getenv("BOT_TOKEN")


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    keyboard = [
        [InlineKeyboardButton("KWH Turun 60%", callback_data="turun")],
        [InlineKeyboardButton("KWH Naik 60%", callback_data="naik")],
        [InlineKeyboardButton("KWH Nol", callback_data="nol")],
        [InlineKeyboardButton("Jam Nyala 600", callback_data="jam")],
    ]

    await update.message.reply_text(
        "⚡ BOT MONITORING DLPD\n\n"
        "Silakan pilih menu pencarian:",
        reply_markup=InlineKeyboardMarkup(keyboard)
    )


async def kwh_turun(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "Permintaan KWH TURUN 60% diterima.\n"
        "Koneksi website DLPD belum diaktifkan."
    )


async def kwh_naik(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "Permintaan KWH NAIK 60% diterima.\n"
        "Koneksi website DLPD belum diaktifkan."
    )


async def kwh_nol(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "Permintaan KWH NOL diterima.\n"
        "Koneksi website DLPD belum diaktifkan."
    )


async def jam_nyala(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "Permintaan JAM NYALA 600 diterima.\n"
        "Koneksi website DLPD belum diaktifkan."
    )


def main():
    if not TOKEN:
        raise RuntimeError("BOT_TOKEN belum diatur.")

    app = Application.builder().token(TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("kwh_turun", kwh_turun))
    app.add_handler(CommandHandler("kwh_naik", kwh_naik))
    app.add_handler(CommandHandler("kwh_nol", kwh_nol))
    app.add_handler(CommandHandler("jam_nyala", jam_nyala))

    app.run_polling()


if __name__ == "__main__":
    main()
