#Expenses Tracker

expensesList = [] #List of all expenses in the form of dictonary
print(" Welcome to the Expense Tracker ")

while True:
    print("==== MENU ====")
    print("1. Add Expense")
    print("2. View All Expenses")
    print("3. View Total Spendings")
    print("4. Exit")

    choice = int(input("Please enter your choice : "))

#ADD Expenses
    if (choice == 1):
        date = str(input("Please Enter the Date of Expenses : "))
        category = str(input("Please Enter the Category of the Expense : (eg. Food, Travel, Stationary) "))
        description = str(input("Please Enter a Short Description : "))
        amount = float(input("Please Enter the Total Amount : "))

        expense= {
            "date" : date,
            "category" : category,
            "description" : description,
            "amount" : amount
        }

        expensesList.append(expense)
        print(" \n Expenses Added Successfully")

#View All Expenses
    elif (choice == 2):
        if( len(expensesList) == 0):
            print("No Expenses Added yet.")
        else:
            print(" ==== Here is your all Expenses =====")
            count = 1
            for eachSpent in expensesList:
                print(f"\n Expense No. {count} -> {eachSpent["date"]}, {eachSpent["category"]}, {eachSpent["description"]}, {eachSpent["amount"]}" )
                count = count + 1

#View Total Spendings
    elif (choice == 3):
        total = 0
        for eachSpent in expensesList:
            total = total + eachSpent["amount"]

        print("\n Your Total Spendings is :" , total)

#Exit
    elif (choice == 4):
        print("Thank you for using the Expense Tracker. Visit Again!")
        break
    else:
        print("Invalid Input. Please Enter a Valid Choice.")         