from telegram.ext import Application, CommandHandler
from config import BOT_TOKEN
from handlers.start import start
from handlers.expense import addexpense
from handlers.income import addincome
from handlers.balance import balance
from handlers.transactions import transactions
from handlers.delete import delete
from handlers.report import report
from handlers.categories import categories
from handlers.help import help_command
from handlers.export import export
from telegram.ext import MessageHandler, filters
from handlers.buttons import handle_buttons
from handlers.categoryreport import categoryreport
from handlers.setbudget import setbudget
from handlers.budget import budget
from handlers.dashboard import dashboard

app = Application.builder().token(BOT_TOKEN).build()

app.add_handler(CommandHandler("start", start))
app.add_handler( CommandHandler("addexpense", addexpense))
app.add_handler(CommandHandler("addincome", addincome))
app.add_handler(CommandHandler("balance", balance))
app.add_handler(CommandHandler("transactions", transactions))
app.add_handler(CommandHandler("delete", delete))
app.add_handler(CommandHandler("report", report))
app.add_handler(CommandHandler("categories", categories))
app.add_handler(CommandHandler("help", help_command))
app.add_handler(CommandHandler("export", export))
app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND,handle_buttons))
app.add_handler(CommandHandler("categoryreport",categoryreport))
app.add_handler(CommandHandler("setbudget", setbudget))
app.add_handler(CommandHandler("budget", budget))
app.add_handler(CommandHandler("dashboard", dashboard))


print("Finance Bot Running...")


app.run_polling()