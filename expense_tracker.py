import json
import datetime

#Create Empty list
expenses = []

#Save data to file
def save_file():
    with open("expenses.json", "w") as file:
        json.dump(expenses, file, indent=4)

#Load data
def load_file():
    global expenses
    try:
        with open("expenses.json", "r") as file:
            expenses = json.load(file)
    except FileNotFoundError:
        expenses = []

#Show menu
def show_menu():
    print("\n======  Expense Tracker  ======")
    print("1. Add Expense")
    print("2. View Expense")
    print("3. Show Total")
    print("4. Delete Expense")
    print("5. Exit")

#Add expense
def add_expense():
    try:
        amount = float(input("Enter the Amount :"))
        if amount <= 0:
            print("Amount must be positive.")
            return
    except ValueError:
        print("Invalid Amount")
        return
        
    category = input("Enter the Category :")
    date = input("Enter the date (DD-MM-YYYY) :")
    format = ["%d-%m-%Y", "%d%m%Y", "%d/%m/%Y"]
    for fmt in format:
        try : 
            valid_date = datetime.datetime.strptime(date, fmt)
            formatted_date = valid_date.strftime("%d-%m-%Y")
            break
        except ValueError:
            continue
    else:
        print("Invalid Date Format.")
        return

    expense = {
        "amount" : amount,
        "category" : category,
        "date" : formatted_date
    }

    expenses.append(expense)
    save_file()
    print("Expense added successfully..!!")

#View expense
def view_expense():
    if not expenses:
        print("No expenses found.")
        return

    print("\n--------  Expense List  --------")
    for index, expense in enumerate(expenses):
        print(f"{index+1}. Amount : {expense['amount']:.2f}, Category : {expense['category']}, Date : {expense['date']}")

#Show total
def show_total():
    view_expense()
    if not expenses:
        return

    total = 0
    for expense in expenses:
        total += expense['amount']
        
    save_file()
    print(f"\nTotal Spending : {total:.2f}")

#Delete expense
def delete_expense():
    view_expense()
    if not expenses:
        return

    try:
        index = int(input("Enter the expense number to delete :")) - 1
        delete = expenses.pop(index)
        save_file()
        print("Deleted :", delete)
    except (ValueError, IndexError):
        print("Invalid selection.")
        return
    

#Main program
def main():
    load_file()
    
    while True:
        show_menu()
        try:
            choice = int(input("Enter your Choice :"))
            if choice == 1:
                add_expense()
            elif choice == 2:
                view_expense()
            elif choice == 3:
                show_total()
            elif choice == 4:
                delete_expense()
            elif choice == 5:
                print("Exiting. Goodbye.!!")
                break
            else:
                print("Invalid Choice")
        except ValueError:
            print("Please enter a valid number.")
            return

main()