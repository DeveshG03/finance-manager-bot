from telegram import Update
from telegram.ext import ContextTypes

from database import SessionLocal
from models.transaction import Transaction

import pandas as pd


async def export(update: Update, context: ContextTypes.DEFAULT_TYPE):

    telegram_id = str(update.effective_user.id)

    db = SessionLocal()

    transactions = db.query(Transaction).filter(
        Transaction.telegram_id == telegram_id
    ).all()

    db.close()
    

    if not transactions:
        await update.message.reply_text(
            "No transactions found."
        )
        return

    data = []

    for t in transactions:
        data.append({
            "ID": t.id,
            "Type": t.transaction_type,
            "Category": t.category,
            "Amount": t.amount,
            "Note": t.note
        })

    df = pd.DataFrame(data)

    filename = f"{telegram_id}_transactions.xlsx"

    df.to_excel(
        filename,
        index=False
    )

    await update.message.reply_document(
        document=open(filename, "rb"),
        filename="transactions.xlsx",
        caption="📤 Finance Report Export"
    )