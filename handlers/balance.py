from telegram import Update
from telegram.ext import ContextTypes

from database import SessionLocal
from models.transaction import Transaction

from sqlalchemy import func


async def balance(update: Update, context: ContextTypes.DEFAULT_TYPE):

    telegram_id = str(update.effective_user.id)

    db = SessionLocal()

    income = db.query(
        func.sum(Transaction.amount)
    ).filter(
        Transaction.telegram_id == telegram_id,
        Transaction.transaction_type == "income"
    ).scalar()

    expense = db.query(
        func.sum(Transaction.amount)
    ).filter(
        Transaction.telegram_id == telegram_id,
        Transaction.transaction_type == "expense"
    ).scalar()

    income = income or 0
    expense = expense or 0

    current_balance = income - expense

    db.close()

    await update.message.reply_text(
        f"""
💰 Finance Summary

Income : ₹{income}

Expense : ₹{expense}

Balance : ₹{current_balance}
"""
    )