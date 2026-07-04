from telegram import Update, ReplyKeyboardMarkup
from telegram.ext import ContextTypes

from database import SessionLocal
from models.user import User


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):

    telegram_id = str(update.effective_user.id)
    name = update.effective_user.first_name

    db = SessionLocal()

    user = db.query(User).filter(
        User.telegram_id == telegram_id
    ).first()

    if not user:
        user = User(
            telegram_id=telegram_id,
            name=name
        )

        db.add(user)
        db.commit()

    db.close()

    keyboard = [
        ["➕ Expense", "➕ Income"],
        ["📊 Balance", "📋 History"],
        ["📈 Report", "📤 Export"],
        ["💰 Budget", "📊 Dashboard"],
        ["📂 Categories", "📊 Category Report"],
        ["❓ Help"]
    ]

    reply_markup = ReplyKeyboardMarkup(
        keyboard,
        resize_keyboard=True
    )

    await update.message.reply_text(
        f"""
🚀 Welcome {name}

Finance Manager Bot

Available Features:

➕ Track Expenses
➕ Track Income
📊 Check Balance
📋 View History
📈 Monthly Reports
📤 Export Excel

Use the buttons below.
""",
        reply_markup=reply_markup
    )