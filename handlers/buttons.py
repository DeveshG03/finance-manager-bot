from telegram import Update
from telegram.ext import ContextTypes

from handlers.balance import balance
from handlers.transactions import transactions
from handlers.report import report
from handlers.export import export
from handlers.categories import categories
from handlers.help import help_command
from handlers.budget import budget
from handlers.dashboard import dashboard
from handlers.categoryreport import categoryreport

async def handle_buttons(
    update: Update,
    context: ContextTypes.DEFAULT_TYPE
):

    text = update.message.text

    if text == "📊 Balance":
        await balance(update, context)

    elif text == "📋 History":
        await transactions(update, context)

    elif text == "📈 Report":
        await report(update, context)

    elif text == "📤 Export":
        await export(update, context)

    elif text == "📂 Categories":
        await categories(update, context)

    elif text == "❓ Help":
        await help_command(update, context)

    elif text == "➕ Expense":

        await update.message.reply_text(
            "Use:\n/addexpense "
        )

    elif text == "➕ Income":

        await update.message.reply_text(
            "Use:\n/addincome "
        )
    elif text == "💰 Budget":
        await budget(update, context)
    elif text == "📊 Dashboard":
        await dashboard(update, context)
    elif text == "📊 Category Report":
        await categoryreport(update, context)   