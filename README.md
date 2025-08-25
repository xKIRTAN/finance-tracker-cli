# 💰 Finance Tracker CLI

A simple and secure **Command-Line Finance Tracker** built with **Python & SQLite**.  
It helps you **manage income, expenses, and budgets**, while providing **visual reports** to track your financial health.

---

## 🚀 Features
- 🔐 **User Accounts** with secure password hashing  
- ➕ Add & view **income and expenses**  
- 📊 Set & track **monthly budgets** automatically  
- 🧾 Generate **budget reports** showing spending, savings, and usage %  
- 🖼️ Save **visual charts** (expenses, savings trend) in an organized folder by month  
- ⚡ Lightweight, simple, and easy-to-use CLI app  

---

## 📂 Project Structure
```

finance-tracker/
│── main.py             # Main CLI application
│── db\_queries.py       # Database functions (SQLite)
│── reports/             # Auto-generated charts (organized by month)
│── README.md           # Project documentation

````

---

## 🔧 Installation
1. Clone the repository:
   ```bash
   git clone https://github.com/your-username/finance-tracker-cli.git
   cd finance-tracker-cli
````

2. Create a virtual environment (recommended):

   ```bash
   python -m venv venv
   source venv/bin/activate   # On Linux/Mac
   venv\Scripts\activate      # On Windows
   ```

3. Install required packages directly:

   ```bash
   pip install matplotlib bcrypt
   ```

---

## ▶️ Usage

Run the app with:

```bash
python main.py
```

### Menu Options:

* **Register / Login**
* **Add & View Income**
* **Add & View Expense**
* **Set / Check Budget**
* **View Budget Report (Income + Expenses + Savings)**
* **Logout**

---

## 📊 Example Output

```
--- Budget Report (2025-08-01 to 2025-08-31) ---
Total Income   : ₹ 50,000
Total Expenses : ₹ 30,000
Budget Set     : ₹ 35,000
Remaining Budget: ₹ 5,000
Savings        : ₹ 20,000
Usage          : 85.7% of Budget
```

---

## 📌 Tech Stack

* **Python 3**
* **SQLite**
* **Matplotlib** (for charts)

---

✨ Manage your finances smartly with **Finance Tracker CLI**!

```

---
