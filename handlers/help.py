from telegram import Update
from telegram.ext import ContextTypes


async def help_command(
    update: Update,
    context: ContextTypes.DEFAULT_TYPE
):

    await update.message.reply_text(
"""
📖 Finance Manager Bot v1.0

🎮 Keyboard Buttons

➕ Expense
➕ Income

📊 Balance
📋 History

📈 Report
📤 Export

📂 Categories
❓ Help

━━━━━━━━━━━━━━

⌨️ Commands

💰 Income

/addincome Salary 25000 June Salary

💸 Expense

/addexpense Food 250 Lunch

📊 Balance

/balance

📋 Transactions

/transactions

🗑 Delete Transaction

/delete 1

📈 Monthly Report

/report

📂 Categories

/categories

📊 Category Report

/categoryreport

💰 Budget Tracking

/ setbudget Food 5000

/budget

📊 Dashboard

/dashboard

📤 Export Excel

/export

━━━━━━━━━━━━━━

🚀 Features

✅ Income Tracking
✅ Expense Tracking
✅ Budget Management
✅ Dashboard Analytics
✅ Category Reports
✅ Monthly Reports
✅ Excel Export
✅ Transaction History
"""
    )