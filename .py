# ==========================================
# Simple Accountant Management System
# ==========================================

transactions = []

def add_transaction():
    print("\n1. Income")
    print("2. Expense")
    choice = input("Choose Transaction Type (1/2): ")

    if choice == "1":
        t_type = "Income"
    elif choice == "2":
        t_type = "Expense"
    else:
        print("Invalid choice!")
        return

    date = input("Enter Date (DD-MM-YYYY): ")
    description = input("Enter Description: ")
    amount = float(input("Enter Amount: ₹"))

    transactions.append({
        "Date": date,
        "Type": t_type,
        "Description": description,
        "Amount": amount
    })

    print("Transaction Added Successfully!")

def view_transactions():
    if not transactions:
        print("\nNo Transactions Found!")
        return

    print("\n------ TRANSACTION HISTORY ------")
    print(f"{'Date':<15}{'Type':<10}{'Description':<20}{'Amount'}")

    for t in transactions:
        print(f"{t['Date']:<15}{t['Type']:<10}{t['Description']:<20}₹{t['Amount']:.2f}")

def financial_summary():
    income = sum(t["Amount"] for t in transactions if t["Type"] == "Income")
    expense = sum(t["Amount"] for t in transactions if t["Type"] == "Expense")
    balance = income - expense

    print("\n------ FINANCIAL SUMMARY ------")
    print(f"Total Income  : ₹{income:.2f}")
    print(f"Total Expense : ₹{expense:.2f}")
    print(f"Net Balance   : ₹{balance:.2f}")

def search_transaction():
    keyword = input("Enter Description to Search: ").lower()
    found = False

    for t in transactions:
        if keyword in t["Description"].lower():
            print(f"{t['Date']} | {t['Type']} | {t['Description']} | ₹{t['Amount']:.2f}")
            found = True

    if not found:
        print("No Matching Transaction Found!")

# Main Menu
while True:
    print("\n========== ACCOUNTANT SYSTEM ==========")
    print("1. Add Transaction")
    print("2. View Transactions")
    print("3. Financial Summary")
    print("4. Search Transaction")
    print("5. Exit")

    choice = input("Enter Your Choice: ")

    if choice == "1":
        add_transaction()
    elif choice == "2":
        view_transactions()
    elif choice == "3":
        financial_summary()
    elif choice == "4":
        search_transaction()
    elif choice == "5":
        print("Thank You for Using Accountant System!")
        break
    else:
        print("Invalid Choice! Please Try Again.")
