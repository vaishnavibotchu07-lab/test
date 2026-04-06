# This File Displays all the Expenses
def showMenu():
    print("\n       Expense Tracker         ")
    print("1. Add Expense")
    print("2. View Expenses")
    print("3. Total Expenses")
    print("4. Exit")

def showExpense(exp):
    if not exp:
        print("No expenses Found")
        return
    
    for e in exp:
        print(f"{e['name']} - ${e['amount']} from {e['category']}")