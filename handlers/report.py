from telegram import Update
from telegram.ext import ContextTypes

from database import SessionLocal
from models.transaction import Transaction

from sqlalchemy import func


async def report(update: Update, context: ContextTypes.DEFAULT_TYPE):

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

    transaction_count = db.query(
        Transaction
    ).filter(
        Transaction.telegram_id == telegram_id
    ).count()

    top_category = db.query(
        Transaction.category,
        func.sum(Transaction.amount).label("total")
    ).filter(
        Transaction.telegram_id == telegram_id,
        Transaction.transaction_type == "expense"
    ).group_by(
        Transaction.category
    ).order_by(
        func.sum(Transaction.amount).desc()
    ).first()

    db.close()

    income = income or 0
    expense = expense or 0

    savings = income - expense

    category_name = "N/A"
    category_total = 0

    if top_category:
        category_name = top_category[0]
        category_total = top_category[1]

    await update.message.reply_text(
        f"""
📊 Monthly Report

💰 Income: ₹{income}

💸 Expense: ₹{expense}

🏦 Savings: ₹{savings}

📝 Transactions: {transaction_count}

🔥 Top Spending Category:
{category_name} (₹{category_total})
"""
    )