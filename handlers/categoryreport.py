from telegram import Update
from telegram.ext import ContextTypes

from database import SessionLocal
from models.transaction import Transaction

from sqlalchemy import func


async def categoryreport(
    update: Update,
    context: ContextTypes.DEFAULT_TYPE
):

    telegram_id = str(update.effective_user.id)

    db = SessionLocal()

    results = db.query(
        Transaction.category,
        func.sum(Transaction.amount)
    ).filter(
        Transaction.telegram_id == telegram_id,
        Transaction.transaction_type == "expense"
    ).group_by(
        Transaction.category
    ).all()

    db.close()

    if not results:
        await update.message.reply_text(
            "No expense records found."
        )
        return

    message = "📊 Spending by Category\n\n"

    for category, total in results:
        
        emoji_map = {"Food": "🍔",
                     "Travel": "🚕",
                     "Shopping": "🛍",
                     "Bills": "💡",
                     "Entertainment": "🎬",
                     "Medical": "🏥",
                     "Education": "📚",
                     "Rent": "🏠",
                     "Other": "📦"
                     }
        emoji = emoji_map.get(category, "📦")
        message += f"{emoji} {category}: ₹{total}\n"

    await update.message.reply_text(message)