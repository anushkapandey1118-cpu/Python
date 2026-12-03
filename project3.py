import csv
import os
from datetime import datetime
EXPENSE_FILE = "expenses.csv"
BUDGET_FILE = "budget.txt"
CATEGORIES = ("food", "travel", "books", "entertainment", "other")
def load_expenses():
    expenses = []
    if os.path.exists(EXPENSE_FILE):
        with open(EXPENSE_FILE, newline="") as f:
            for row in csv.DictReader(f):
                expenses.append({
                    "date": row["date"],
                    "category": row["category"],
                    "amount": float(row["amount"])
                })
    return expenses
def save_expenses(expenses):
    with open(EXPENSE_FILE, "w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=["date", "category", "amount"])
        writer.writeheader()
        writer.writerows(expenses)
def load_budget():
    if os.path.exists(BUDGET_FILE):
        with open(BUDGET_FILE) as f:
            return float(f.read())
    return 0.0
def save_budget(budget):
    with open(BUDGET_FILE, "w") as f:
        f.write(str(budget))
def get_amount(prompt):
    while True:
        try:
            amount = float(input(prompt))
            if amount > 0:
                return amount
            print("Amount must be more than 0.")
        except ValueError:
            print("Please enter a number.")
def get_category():
    while True:
        print("Categories:", ", ".join(CATEGORIES))
        category = input("Category: ").strip().lower()
        if category in CATEGORIES:
            return category
        print("Invalid category, try again.")
def add_expense(expenses):
    category = get_category()
    amount = get_amount("Amount (Rs): ")
    date = datetime.now().strftime("%Y-%m-%d")
    expenses.append({"date": date, "category": category, "amount": amount})
    save_expenses(expenses)
    print("Expense saved!")
def view_expenses(expenses):
    if len(expenses) == 0:
        print("No expenses yet.")
        return
    for i, e in enumerate(expenses, start=1):
        print(f"{i}. {e['date']}  {e['category']:<15} Rs {e['amount']:.2f}")
def set_budget():
    budget = get_amount("Enter your monthly budget (Rs): ")
    save_budget(budget)
    print("Budget saved!")
def show_summary(expenses, budget):
    month = datetime.now().strftime("%Y-%m")
    totals = {}
    total_spent = 0
    for e in expenses:
        if e["date"].startswith(month):
            totals[e["category"]] = totals.get(e["category"], 0) + e["amount"]
            total_spent += e["amount"]
    if total_spent == 0:
        print("No expenses this month.")
        return
    print(f"\n--- Summary for {month} ---")
    for category, amount in totals.items():
        print(f"{category:<15} Rs {amount:.2f}")
    print(f"Total spent: Rs {total_spent:.2f}")
    top = max(totals, key=totals.get)
    print(f"Highest spending category: {top}")
    if budget == 0:
        print("(Set a budget to get alerts.)")
    else:
        used = total_spent / budget * 100
        print(f"Budget used: {used:.0f}% of Rs {budget:.2f}")
        if used > 100:
            print("ALERT: You are OVER budget!")
        elif used >= 80:
            print("WARNING: You have used more than 80% of your budget.")
        else:
            print("Good job, you are within budget.")
def main():
    expenses = load_expenses()
    budget = load_budget()
    while True:
        print("\n=== STUDENT BUDGET ANALYZER ===")
        print("1. Add expense")
        print("2. View expenses")
        print("3. Set monthly budget")
        print("4. Monthly summary")
        print("5. Exit")
        choice = input("Choose (1-5): ").strip()
        
        if choice == "1":
            add_expense(expenses)
        elif choice == "2":
            view_expenses(expenses)
        elif choice == "3":
            set_budget()
            budget = load_budget()
        elif choice == "4":
            show_summary(expenses, budget)
        elif choice == "5":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Enter a number from 1 to 5.")
            
            
if __name__ == "__main__":
    main()