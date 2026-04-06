# Main File for Logic
from utils.inputHandler import getExpenseInput
from utils.fileManager import saveExpenses, loadExpenses
from utils.calc import calc
from utils.display import showExpense, showMenu

def main():
    while True:
        showMenu()
        choice = input("Enter Choice : ")

        if choice == '1':
            exp = getExpenseInput()
            saveExpenses(exp)
        
        elif choice == '2':
            exp = loadExpenses()
            showExpense(exp)
        
        elif choice == '3':
            exp = loadExpenses()
            ttl = calc(exp)
            print(f"Total Expense is {ttl}")
        
        elif choice == '4':
            print('Exiting...')
            break
        else:
            print("Invalid Choice.")

if __name__ == '__main__':
    main()