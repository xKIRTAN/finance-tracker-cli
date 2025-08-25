from db_queries import (
    connect_db, create_tables,
    create_user, get_user,
    add_income, get_incomes,
    add_expense, get_expenses,
    set_budget, get_budget,
    get_total_income, get_total_expense, get_expense_by_category
)
from datetime import date, datetime
import matplotlib.pyplot as plt
import os
import platform
from colorama import init, Fore, Style


init(autoreset=True)


def main():
    conn, cursor = connect_db()
    create_tables(cursor, conn)

    print(Fore.CYAN + Style.BRIGHT + "💰 Welcome to Finance Tracker CLI 💰")

    while True:
        choice = input(
            Fore.YELLOW + "\n1. Register\n2. Login\n3. Exit\nChoose option: " + Style.RESET_ALL
        )

        if choice == "1":
            username = input("Enter username: ")
            email = input("Enter email: ")
            password = input("Enter password: ")
            try:
                create_user(cursor, conn, username, email, password)
                print(Fore.GREEN + "✅ User registered successfully!")
            except Exception as e:
                print(Fore.RED + "❌ Error:", e)

        elif choice == "2":
            username = input("Username: ")
            password = input("Password: ")
            user = get_user(cursor, username, password)
            if user:
                print(Fore.GREEN + f"✅ Login successful. Welcome {user[1]}!")
                user_id = user[0]
                user_menu(conn, cursor, user_id)
            else:
                print(Fore.RED + "❌ Invalid username or password.")

        elif choice == "3":
            print(Fore.CYAN + "👋 Goodbye!")
            break
        else:
            print(Fore.RED + "⚠️ Invalid choice.")


def user_menu(conn, cursor, user_id):
    while True:
        choice = input(
            Fore.CYAN + "\n--- Main Menu ---\n"
            "1. Add Income\n"
            "2. View Incomes\n"
            "3. Add Expense\n"
            "4. View Expenses\n"
            "5. Set Budget\n"
            "6. View Budget Report\n"
            "7. Generate Visual Report 📊\n"
            "8. Logout\n"
            "Choose option: " + Style.RESET_ALL
        )

        if choice == "1":
            try:
                amount = float(input("Enter amount: "))
                source = input("Enter source: ")
                notes = input("Enter notes (optional): ")

                date_input = input("Enter date (YYYY-MM-DD) or press Enter for today: ")
                entry_date = date_input.strip() or date.today().isoformat()

                add_income(cursor, conn, user_id, amount, source, entry_date, notes)
                print(Fore.GREEN + "✅ Income added!")
            except ValueError:
                print(Fore.RED + "⚠️ Invalid input. Please enter a valid number.")

        elif choice == "2":
            incomes = get_incomes(cursor, user_id)
            print(Fore.CYAN + "\n--- Incomes ---")
            if not incomes:
                print("No incomes recorded yet.")
            else:
                for inc in incomes:
                    print(Fore.GREEN + f"₹{inc[0]} | {inc[1]} | {inc[2]} | {inc[3]}")

        elif choice == "3":
            try:
                amount = float(input("Enter amount: "))
                category = input("Enter category: ")
                notes = input("Enter notes (optional): ")
                date_input = input("Enter date (YYYY-MM-DD) or press Enter for today: ")
                entry_date = date_input.strip() or date.today().isoformat()

                add_expense(cursor, conn, user_id, amount, category, entry_date, notes)
                print(Fore.RED + "✅ Expense added!")
            except ValueError:
                print(Fore.RED + "⚠️ Invalid input. Please enter a valid number.")

        elif choice == "4":
            expenses = get_expenses(cursor, user_id)
            print(Fore.CYAN + "\n--- Expenses ---")
            if not expenses:
                print("No expenses recorded yet.")
            else:
                for exp in expenses:
                    print(Fore.RED + f"₹{exp[0]} | {exp[1]} | {exp[2]} | {exp[3]}")

        elif choice == "5":
            try:
                amount = float(input("Enter budget amount: "))
                today = date.today()
                start_date = today.replace(day=1).isoformat()
                end_date = (
                    date(today.year, today.month + 1, 1).isoformat()
                    if today.month < 12
                    else date(today.year + 1, 1, 1).isoformat()
                )

                set_budget(cursor, conn, user_id, amount, start_date, end_date)
                print(Fore.GREEN + f"✅ Budget of ₹{amount} set for {start_date} to {end_date}")
            except ValueError:
                print(Fore.RED + "⚠️ Invalid input. Please enter a valid number.")

        elif choice == "6":
            show_budget_report(cursor, user_id)

        elif choice == "7":
            generate_visual_report(cursor, user_id)

        elif choice == "8":
            print(Fore.CYAN + "👋 Logging out...")
            break
        else:
            print(Fore.RED + "⚠️ Invalid choice.")


def show_budget_report(cursor, user_id):
    today = date.today()
    start_date = today.replace(day=1).isoformat()
    end_date = (
        date(today.year, today.month + 1, 1).isoformat()
        if today.month < 12
        else date(today.year + 1, 1, 1).isoformat()
    )

    # FIX: get the latest budget if available
    budget = get_budget(cursor, user_id, start_date, end_date)
    spent = get_total_expense(cursor, user_id, start_date, end_date)
    income = get_total_income(cursor, user_id, start_date, end_date)
    percent_used = (spent / budget * 100) if budget > 0 else 0

    print(Fore.CYAN + f"\n📊 Budget Report for {today.strftime('%B %Y')}")
    print(Fore.GREEN + f"Income: ₹{income}")
    print(Fore.RED + f"Spent: ₹{spent}")
    print(Fore.YELLOW + f"Budget: ₹{budget}")
    print(Fore.CYAN + f"Remaining: ₹{budget - spent}")
    print(
        (Fore.RED if percent_used > 80 else Fore.GREEN)
        + f"Usage: {percent_used:.2f}%"
    )


def generate_visual_report(cursor, user_id):
    today = date.today()
    month_folder = today.strftime("%Y-%m")
    reports_dir = os.path.join("reports", month_folder)
    os.makedirs(reports_dir, exist_ok=True)

    start_date = today.replace(day=1).isoformat()
    end_date = (
        date(today.year, today.month + 1, 1).isoformat()
        if today.month < 12
        else date(today.year + 1, 1, 1).isoformat()
    )

    total_income = get_total_income(cursor, user_id, start_date, end_date)
    total_expense = get_total_expense(cursor, user_id, start_date, end_date)
    categories = get_expense_by_category(cursor, user_id, start_date, end_date)

    # Income vs Expense Bar
    income_vs_expense_path = os.path.join(reports_dir, "income_vs_expense.png")
    plt.figure(figsize=(5, 4))
    plt.bar(["Income", "Expense"], [total_income, total_expense], color=["green", "red"])
    plt.title("Income vs Expense")
    plt.ylabel("Amount (₹)")
    plt.savefig(income_vs_expense_path)
    plt.close()

    # Expense by Category Pie
    if categories:
        labels, values = zip(*categories)
        expense_breakdown_path = os.path.join(reports_dir, "expense_breakdown.png")
        plt.figure(figsize=(5, 5))
        plt.pie(values, labels=labels, autopct="%1.1f%%", startangle=140)
        plt.title("Expense Breakdown by Category")
        plt.savefig(expense_breakdown_path)
        plt.close()
    else:
        expense_breakdown_path = None

    print(Fore.GREEN + f"📊 Visual reports saved in: {reports_dir}")

    # Auto-open images
    for path in [income_vs_expense_path, expense_breakdown_path]:
        if path and os.path.exists(path):
            if platform.system() == "Darwin":  # macOS
                os.system(f"open '{path}'")
            elif platform.system() == "Windows":
                os.startfile(path)
            else:  # Linux
                os.system(f"xdg-open '{path}'")


if __name__ == "__main__":
    main()
