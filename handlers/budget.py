from telegram import Update
from telegram.ext import ContextTypes
from sqlalchemy import func

from database import SessionLocal
from models.budget import Budget
from models.transaction import Transaction


async def budget(update: Update, context: ContextTypes.DEFAULT_TYPE):

    db = SessionLocal()

    budgets = db.query(Budget).filter(
        Budget.telegram_id == str(update.effective_user.id)
    ).all()

    if not budgets:
        await update.message.reply_text(
            "No budgets configured."
        )
        return

    message = "💰 Budget Status\n\n"

    for b in budgets:

        spent = db.query(
            func.sum(Transaction.amount)
        ).filter(
            Transaction.telegram_id == str(update.effective_user.id),
            Transaction.transaction_type == "expense",
            Transaction.category == b.category
        ).scalar()

        spent = spent or 0

        remaining = b.monthly_limit - spent

        message += (
            f"{b.category}\n"
            f"Limit: ₹{b.monthly_limit}\n"
            f"Spent: ₹{spent}\n"
            f"Remaining: ₹{remaining}\n\n"
        )

    db.close()

    await update.message.reply_text(message)