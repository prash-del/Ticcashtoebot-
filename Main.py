from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, MessageHandler, filters
import os

# Bot token from Railway environment variable
TOKEN = os.getenv("TOKEN")

# /start command
async def start(update: Update, context):
    await update.message.reply_text(
        "👋 Welcome to TicCash Toe!\nSend ₹10 to UPI ID: revolutioniq@upi\nThen reply 'Paid' to start your match."
    )

# Paid message handler
async def paid(update: Update, context):
    await update.message.reply_text(
        "✅ Payment received!\n🎮 Match starting...\n⬜⬜⬜\n⬜⬜⬜\n⬜⬜⬜\nType your move like A1, B2 etc."
    )

# Bot setup
app = ApplicationBuilder().token(TOKEN).build()
app.add_handler(CommandHandler("start", start))
app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, paid))
app.run_polling()￼Enter
