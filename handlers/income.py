from telegram import Update
from telegram.ext import ContextTypes

from database import SessionLocal
from models.transaction import Transaction

async def addincome(update: Update, context: ContextTypes.DEFAULT_TYPE):

    try:
        category = context.args[0]
        amount = float(context.args[1])

        note = " ".join(context.args[2:]) if len(context.args) > 2 else ""

        transaction = Transaction(
            telegram_id=str(update.effective_user.id),
            transaction_type="income",
            category=category,
            amount=amount,
            note=note
        )

        db = SessionLocal()

        db.add(transaction)
        db.commit()

        db.close()

        await update.message.reply_text(
            f"✅ Income Added\n\nCategory: {category}\nAmount: ₹{amount}\nNote: {note}"
        )

    except Exception:
        await update.message.reply_text(
            "Usage:\n/addincome"
        )