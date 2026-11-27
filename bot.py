import os
from dotenv import load_dotenv
from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, ContextTypes

from vouchers import generate_voucher
from router import create_hotspot_user

load_dotenv()

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("Welcome to SmartLink Hub! Send /testbuy to try a test voucher.")

async def testbuy(update: Update, context: ContextTypes.DEFAULT_TYPE):
    username, password = generate_voucher()
    create_hotspot_user(username, password, 24)
    await update.message.reply_text(
        f"Your access voucher:\n"
        f"Username: {username}\n"
        f"Password: {password}\n"
        f"Valid for 24 hours."
    )

app = ApplicationBuilder().token(os.getenv("BOT_TOKEN")).build()
app.add_handler(CommandHandler("start", start))
app.add_handler(CommandHandler("testbuy", testbuy))
app.run_polling()