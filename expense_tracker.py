import json

FILE_NAME = "expenses.json"


def load_expenses():
    try:
        with open(FILE_NAME, "r") as file:
            return json.load(file)
    except FileNotFoundError:
        return []


def save_expenses(expenses):
    with open(FILE_NAME, "w") as file:
        json.dump(expenses, file, indent=4)


def add_expense(expenses):
    date = input("Enter Date (DD-MM-YYYY): ")
    category = input("Enter Category: ")
    amount = float(input("Enter Amount: ₹"))

    expenses.append({
        "date": date,
        "category": category,
        "amount": amount
    })

    save_expenses(expenses)
    print("Expense Added Successfully!")


def view_all_expenses(expenses):
    if not expenses:
        print("No expenses found.")
        return

    print("\n===== ALL EXPENSES =====")

    for expense in expenses:
        print(
            f"Date: {expense['date']} | "
            f"Category: {expense['category']} | "
            f"Amount: ₹{expense['amount']}"
        )


def search_by_date(expenses):
    search_date = input("Enter Date (DD-MM-YYYY): ")

    found = False

    print("\n===== SEARCH RESULTS =====")

    for expense in expenses:
        if expense["date"] == search_date:
            print(
                f"Category: {expense['category']} | "
                f"Amount: ₹{expense['amount']}"
            )
            found = True

    if not found:
        print("No transactions found.")


def view_month_transactions(expenses):
    month = input("Enter Month and Year (MM-YYYY): ")

    total = 0
    found = False

    print("\n===== MONTHLY TRANSACTIONS =====")

    for expense in expenses:
        if expense["date"][3:] == month:
            print(
                f"Date: {expense['date']} | "
                f"Category: {expense['category']} | "
                f"Amount: ₹{expense['amount']}"
            )
            total += expense["amount"]
            found = True

    if found:
        print(f"\nTotal Monthly Expense: ₹{total}")
    else:
        print("No transactions found.")


def total_expenses(expenses):
    total = sum(expense["amount"] for expense in expenses)

    print("\n===== TOTAL EXPENSES =====")
    print(f"₹{total}")


def category_summary(expenses):
    summary = {}

    for expense in expenses:
        category = expense["category"]

        if category in summary:
            summary[category] += expense["amount"]
        else:
            summary[category] = expense["amount"]

    print("\n===== CATEGORY SUMMARY =====")

    for category, amount in summary.items():
        print(f"{category}: ₹{amount}")


def monthly_report(expenses):
    month = input("Enter Month and Year (MM-YYYY): ")

    total = 0
    category_summary_data = {}
    highest_expense = None

    for expense in expenses:
        if expense["date"][3:] == month:

            total += expense["amount"]

            category = expense["category"]

            if category in category_summary_data:
                category_summary_data[category] += expense["amount"]
            else:
                category_summary_data[category] = expense["amount"]

            if highest_expense is None or expense["amount"] > highest_expense["amount"]:
                highest_expense = expense

    if total == 0:
        print("No transactions found for this month.")
        return

    print("\n===== MONTHLY REPORT =====")
    print(f"Month: {month}")
    print(f"Total Expenses: ₹{total}")

    print("\nCategory Wise Spending:")
    for category, amount in category_summary_data.items():
        print(f"{category}: ₹{amount}")

    print("\nHighest Expense:")
    print(
        f"Category: {highest_expense['category']} | "
        f"Amount: ₹{highest_expense['amount']} | "
        f"Date: {highest_expense['date']}"
    )

    most_spent_category = max(
        category_summary_data,
        key=category_summary_data.get
    )

    print("\nMost Spending Category:")
    print(most_spent_category)


def main():
    expenses = load_expenses()

    while True:
        print("\n========== EXPENSE TRACKER ==========")
        print("1. Add Expense")
        print("2. View All Expenses")
        print("3. Search By Date")
        print("4. View Monthly Transactions")
        print("5. Total Expenses")
        print("6. Category Summary")
        print("7. Monthly Report")
        print("8. Exit")

        choice = input("Enter Choice: ")

        if choice == "1":
            add_expense(expenses)

        elif choice == "2":
            view_all_expenses(expenses)

        elif choice == "3":
            search_by_date(expenses)

        elif choice == "4":
            view_month_transactions(expenses)

        elif choice == "5":
            total_expenses(expenses)

        elif choice == "6":
            category_summary(expenses)

        elif choice == "7":
            monthly_report(expenses)

        elif choice == "8":
            print("Thank You!")
            break

        else:
            print("Invalid Choice!")


if __name__ == "__main__":
    main()