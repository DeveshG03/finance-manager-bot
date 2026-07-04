from telegram import Update
from telegram.ext import ContextTypes

async def categories(update: Update, context: ContextTypes.DEFAULT_TYPE):

    await update.message.reply_text(
"""
📂 Expense Categories

🍔 Food
🚕 Travel
🛍 Shopping
💡 Bills
🎬 Entertainment
🏥 Medical
📚 Education
🏠 Rent
📦 Other
"""
    )