from telegram import Update
from telegram.ext import ContextTypes

from database import SessionLocal
from models.transaction import Transaction

async def addexpense(update: Update, context: ContextTypes.DEFAULT_TYPE):

    try:
        category = context.args[0]
        VALID_CATEGORIES = [
            "Food",
            "Travel",
            "Shopping",
            "Bills",
            "Entertainment",
            "Medical",
            "Education",
            "Rent",
            "Other"
            ]
        if category not in VALID_CATEGORIES:
            await update.message.reply_text(
                "❌ Invalid Category\n\nUse /categories to view valid categories."
                )
            return
        amount = float(context.args[1])

        note = " ".join(context.args[2:]) if len(context.args) > 2 else ""

        transaction = Transaction(
            telegram_id=str(update.effective_user.id),
            transaction_type="expense",
            category=category,
            amount=amount,
            note=note
        )

        db = SessionLocal()

        db.add(transaction)
        db.commit()

        db.close()

        await update.message.reply_text(
            f"✅ Expense Added\n\nCategory: {category}\nAmount: ₹{amount}\nNote: {note}"
        )

    except Exception:
        await update.message.reply_text(
            "Usage:\n/addexpense"
        )