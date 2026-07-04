from telegram import Update
from telegram.ext import ContextTypes
from sqlalchemy import func

from database import SessionLocal
from models.transaction import Transaction


async def dashboard(update: Update, context: ContextTypes.DEFAULT_TYPE):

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

    savings = income - expense

    count = db.query(Transaction).filter(
        Transaction.telegram_id == telegram_id
    ).count()

    top_category = db.query(
        Transaction.category,
        func.sum(Transaction.amount)
    ).filter(
        Transaction.telegram_id == telegram_id,
        Transaction.transaction_type == "expense"
    ).group_by(
        Transaction.category
    ).order_by(
        func.sum(Transaction.amount).desc()
    ).first()

    db.close()

    top_text = "N/A"

    if top_category:
        top_text = f"{top_category[0]} ₹{top_category[1]}"

    await update.message.reply_text(
        f"""
📊 Finance Dashboard

💰 Income: ₹{income}

💸 Expense: ₹{expense}

🏦 Savings: ₹{savings}

📝 Transactions: {count}

🔥 Top Category:
{top_text}
"""
    )