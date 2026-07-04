# 💰 Finance Manager Telegram Bot

A Telegram-based Personal Finance Management Bot built using Python, SQLAlchemy, SQLite, and the Telegram Bot API.

The bot helps users track income and expenses, manage budgets, generate reports, and export financial data to Excel directly from Telegram.

---

## 🚀 Features

### 💰 Income Tracking
Add income records directly from Telegram.

Example:

/addincome Salary 25000 June Salary

### 💸 Expense Tracking
Track daily expenses.

Example:

/addexpense Food 250 Lunch

### 📊 Balance Summary
View current balance.

Command:

/balance

### 📋 Transaction History
View all recorded transactions.

Command:

/transactions

### 🗑 Delete Transactions
Remove unwanted entries.

Example:

/delete 1

### 📈 Monthly Report
Generate monthly financial reports.

Command:

/report

### 📂 Expense Categories

Supported Categories:

- Food
- Travel
- Shopping
- Bills
- Entertainment
- Medical
- Education
- Rent
- Other

Command:

/categories

### 📊 Category-wise Report

Command:

/categoryreport

### 💰 Budget Tracking

Set category budgets:

/setbudget Food 5000

View budget status:

/budget

### 📊 Finance Dashboard

Command:

/dashboard

Dashboard includes:

- Total Income
- Total Expense
- Savings
- Transaction Count
- Top Spending Category

### 📤 Excel Export

Export all transactions to Excel.

Command:

/export

---

## 🎮 Telegram Keyboard Buttons

The bot includes an interactive keyboard:

- ➕ Expense
- ➕ Income
- 📊 Balance
- 📋 History
- 📈 Report
- 📤 Export
- 💰 Budget
- 📊 Dashboard
- 📂 Categories
- ❓ Help

---

## 🛠 Tech Stack

- Python 3
- python-telegram-bot
- SQLAlchemy
- SQLite
- Pandas
- OpenPyXL
- Telegram Bot API

---

## 📁 Project Structure

finance_bot/
│
├── handlers/
├── models/
│
├── bot.py
├── database.py
├── config.py
├── create_tables.py
├── requirements.txt
└── README.md

---

## 🔧 Installation

Clone repository:

```bash
git clone https://github.com/DeveshG03/finance-manager-bot.git
cd finance-manager-bot
```

Create virtual environment:

```bash
python -m venv venv
```

Activate:

```bash
venv\Scripts\activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Create .env file:

```env
BOT_TOKEN=YOUR_TELEGRAM_BOT_TOKEN
```

Run:

```bash
python create_tables.py
python bot.py
```

---

## 📸 Screenshots

Add screenshots of:

- Dashboard
- Monthly Report
- Category Report
- Budget Tracking
- Export Feature

---

## 👨‍💻 Author

Devesh Pal

B.Sc Information Technology

Mumbai, India

---

## 📄 License

This project is open-source and available under the MIT License.
