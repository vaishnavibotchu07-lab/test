# This File Handles the Input and Output Operations of the Data (expenses.txt)

def getExpenseInput():
    name = input("Enter the Expense Name : ")
    amt = float((input("Enter Amount : ")))
    category = input("Enter Category : ")

    return {
        "name" : name,
        "amount" : amt,
        "category" : category
    }