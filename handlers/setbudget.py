from telegram import Update
from telegram.ext import ContextTypes

from database import SessionLocal
from models.budget import Budget


async def setbudget(update: Update, context: ContextTypes.DEFAULT_TYPE):

    try:
        category = context.args[0]
        amount = float(context.args[1])

        db = SessionLocal()

        existing = db.query(Budget).filter(
            Budget.telegram_id == str(update.effective_user.id),
            Budget.category == category
        ).first()

        if existing:
            existing.monthly_limit = amount
        else:
            budget = Budget(
                telegram_id=str(update.effective_user.id),
                category=category,
                monthly_limit=amount
            )

            db.add(budget)

        db.commit()
        db.close()

        await update.message.reply_text(
            f"✅ Budget Set\n\n{category}: ₹{amount}"
        )

    except:
        await update.message.reply_text(
            "Usage:\n/setbudget Food 5000"
        )