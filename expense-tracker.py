import sqlite3

# Create database connection
conn = sqlite3.connect("expenses.db")
cursor = conn.cursor()

# Create table
cursor.execute("""
CREATE TABLE IF NOT EXISTS expenses(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    title TEXT,
    amount REAL,
    category TEXT
)
""")

conn.commit()


def add_expense():
    title = input("Enter expense name: ")
    amount = float(input("Enter amount: "))
    category = input("Enter category: ")

    cursor.execute(
        "INSERT INTO expenses(title, amount, category) VALUES(?,?,?)",
        (title, amount, category)
    )

    conn.commit()
    print("Expense added successfully!")


def view_expenses():
    cursor.execute("SELECT * FROM expenses")
    records = cursor.fetchall()

    print("\n--- Expenses ---")
    for expense in records:
        print(expense)


def total_expense():
    cursor.execute("SELECT SUM(amount) FROM expenses")
    total = cursor.fetchone()[0]

    print("Total Expense:", total if total else 0)


while True:
    print("\nExpense Tracker")
    print("1. Add Expense")
    print("2. View Expenses")
    print("3. Total Expense")
    print("4. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        add_expense()

    elif choice == "2":
        view_expenses()

    elif choice == "3":
        total_expense()

    elif choice == "4":
        break

    else:
        print("Invalid choice")

conn.close()
