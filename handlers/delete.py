from telegram import Update
from telegram.ext import ContextTypes

from database import SessionLocal
from models.transaction import Transaction


async def delete(update: Update, context: ContextTypes.DEFAULT_TYPE):

    try:
        transaction_id = int(context.args[0])

        db = SessionLocal()

        transaction = db.query(Transaction).filter(
            Transaction.id == transaction_id,
            Transaction.telegram_id == str(update.effective_user.id)
        ).first()

        if not transaction:
            await update.message.reply_text(
                "Transaction not found."
            )
            db.close()
            return

        db.delete(transaction)
        db.commit()
        db.close()

        await update.message.reply_text(
            f"✅ Transaction #{transaction_id} deleted"
        )

    except:
        await update.message.reply_text(
            "Usage:\n/delete 1"
        )