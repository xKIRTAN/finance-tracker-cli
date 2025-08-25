import sqlite3
from datetime import date


def connect_db():
    conn = sqlite3.connect("finance.db")
    cursor = conn.cursor()
    return conn, cursor


def create_tables(cursor, conn):
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT UNIQUE,
            email TEXT UNIQUE,
            password TEXT
        )
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS incomes (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER,
            amount REAL,
            source TEXT,
            date TEXT,
            notes TEXT,
            FOREIGN KEY(user_id) REFERENCES users(id)
        )
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS expenses (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER,
            amount REAL,
            category TEXT,
            date TEXT,
            notes TEXT,
            FOREIGN KEY(user_id) REFERENCES users(id)
        )
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS budgets (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER,
            amount REAL,
            start_date TEXT,
            end_date TEXT,
            FOREIGN KEY(user_id) REFERENCES users(id)
        )
    """)
    conn.commit()


# ---------------- USER FUNCTIONS ----------------
def create_user(cursor, conn, username, email, password):
    cursor.execute("INSERT INTO users (username, email, password) VALUES (?, ?, ?)",
                   (username, email, password))
    conn.commit()


def get_user(cursor, username, password):
    cursor.execute("SELECT * FROM users WHERE username=? AND password=?",
                   (username, password))
    return cursor.fetchone()


# ---------------- INCOME FUNCTIONS ----------------
def add_income(cursor, conn, user_id, amount, source, date, notes):
    cursor.execute("INSERT INTO incomes (user_id, amount, source, date, notes) VALUES (?, ?, ?, ?, ?)",
                   (user_id, amount, source, date, notes))
    conn.commit()


def get_incomes(cursor, user_id):
    cursor.execute("SELECT amount, source, date, notes FROM incomes WHERE user_id=? ORDER BY date DESC",
                   (user_id,))
    return cursor.fetchall()


def get_total_income(cursor, user_id, start_date=None, end_date=None):
    if start_date and end_date:
        cursor.execute("SELECT SUM(amount) FROM incomes WHERE user_id=? AND date BETWEEN ? AND ?",
                       (user_id, start_date, end_date))
    else:
        cursor.execute("SELECT SUM(amount) FROM incomes WHERE user_id=?",
                       (user_id,))
    result = cursor.fetchone()[0]
    return result if result else 0.0


# ---------------- EXPENSE FUNCTIONS ----------------
def add_expense(cursor, conn, user_id, amount, category, date, notes):
    cursor.execute("INSERT INTO expenses (user_id, amount, category, date, notes) VALUES (?, ?, ?, ?, ?)",
                   (user_id, amount, category, date, notes))
    conn.commit()


def get_expenses(cursor, user_id):
    cursor.execute("SELECT amount, category, date, notes FROM expenses WHERE user_id=? ORDER BY date DESC",
                   (user_id,))
    return cursor.fetchall()


def get_total_expense(cursor, user_id, start_date=None, end_date=None):
    if start_date and end_date:
        cursor.execute("SELECT SUM(amount) FROM expenses WHERE user_id=? AND date BETWEEN ? AND ?",
                       (user_id, start_date, end_date))
    else:
        cursor.execute("SELECT SUM(amount) FROM expenses WHERE user_id=?",
                       (user_id,))
    result = cursor.fetchone()[0]
    return result if result else 0.0


def get_expense_by_category(cursor, user_id, start_date=None, end_date=None):
    if start_date and end_date:
        cursor.execute("""
            SELECT category, SUM(amount) 
            FROM expenses 
            WHERE user_id=? AND date BETWEEN ? AND ?
            GROUP BY category
        """, (user_id, start_date, end_date))
    else:
        cursor.execute("""
            SELECT category, SUM(amount) 
            FROM expenses 
            WHERE user_id=? 
            GROUP BY category
        """, (user_id,))
    return cursor.fetchall()


# ---------------- BUDGET FUNCTIONS ----------------
def set_budget(cursor, conn, user_id, amount, start_date, end_date):
    cursor.execute("INSERT INTO budgets (user_id, amount, start_date, end_date) VALUES (?, ?, ?, ?)",
                   (user_id, amount, start_date, end_date))
    conn.commit()


def get_budget(cursor, user_id, start_date, end_date):
    cursor.execute("""
        SELECT amount FROM budgets 
        WHERE user_id=? AND start_date=? AND end_date=? 
        ORDER BY id DESC LIMIT 1
    """, (user_id, start_date, end_date))
    result = cursor.fetchone()
    return result[0] if result else 0.0
