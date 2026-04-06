# This File Connects the Data (expenses.txt) and Save the Data
FILE_PATH = '/home/atom/Learning/Python/Smart CLI Expense Tracker/data/expenses.txt'

def saveExpenses(exp):
    with open(FILE_PATH, "a") as f:
        line = f"{exp['name']}, {exp['amount']}, {exp['category']}\n"
        f.write(line)

def loadExpenses():
    exp = []
    try:
        with open(FILE_PATH, "r") as f:
            for line in f:
                name, amount, category = line.strip().split(",")
                exp.append({
                    "name" : name,
                    "amount" : amount,
                    "category" : category
                })
    except FileNotFoundError:
        pass
    return exp