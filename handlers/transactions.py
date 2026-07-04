from telegram import Update
from telegram.ext import ContextTypes

from database import SessionLocal
from models.transaction import Transaction


async def transactions(update: Update, context: ContextTypes.DEFAULT_TYPE):

    telegram_id = str(update.effective_user.id)

    db = SessionLocal()

    records = db.query(Transaction).filter(
        Transaction.telegram_id == telegram_id
    ).all()

    db.close()
    

    if not records:
        await update.message.reply_text(
            "No transactions found."
        )
        return

    message = "📋 Transaction History\n\n"

    for i, record in enumerate(records, start=1):
        emoji = "💸" if record.transaction_type == "expense" else "💰"

        message += (
            f"{i}. {emoji} {record.transaction_type.upper()}\n"
            f"Category: {record.category}\n"
            f"Amount: ₹{record.amount}\n"
            f"Note: {record.note}\n\n"
        )

    await update.message.reply_text(message)