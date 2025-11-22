# Expense Tracker Project

expensesList = [] # List of all expenses in form of dictionary
print("Welcome to Expense Tracker")

while True:
    print("====MENU====")
    print("1) Add Expense")
    print("2) View All Expenses")
    print("3) View total spending")
    print("4) Exit")

    choice = int(input("Please enter your choice : "))

    if(choice == 1) :

        # Add expense
        date = input("Enter the date : ")
        category = input("Enter your expense category : ")
        description = input("Enter the description of your expense : ")
        amount = float(input("Enter your expense amount : "))

        expense = {
            "date" : date,
            "category" : category,
            "description" : description,
            "amount" :amount
        }

        expensesList.append(expense)
        print("\nExpense is added successfully.")

    elif(choice == 2) :

        # View all expenses
        if(len(expensesList) == 0) :
            print("No expenses added")
        else :
            print("====Your Expense====")

            count = 1
            for eachExpense in expensesList :
                print(f"Expense Number {count} -> {eachExpense["date"]}, {eachExpense["category"]}, {eachExpense["description"]}, {eachExpense["amount"]}")
                count += 1

    elif(choice == 3) :

        # View total spending
        if(choice == 3) :
            total = 0
            for eachExpense in expensesList :
                total = total + eachExpense["amount"]

            print("\nTotal Expense : ", total)

    elif(choice == 4) :

        # Exit
        print("Thanks for using this Expense Tracker")
        break

    else :
        print("Invalid choice. Try Again!")