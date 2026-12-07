print("Welcome to expense manager!!")

expenses_name = []
amounts = []

while True:
    print("1. Add expense")
    print("2. View all expenses")
    print("3. See total")
    print("4. Delete expense")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        name = input("Enter expense name: ")
        while True:
            try:
                amount = int(input("Enter amount: "))
                if amount > 0:
                    break
                print("Amount must be above zero")
            except ValueError:
                print("Please enter a number, like 50")
        expenses_name.append(name)
        amounts.append(amount)
        print("Expense added!")

    elif choice == "2":
        if len(expenses_name) == 0:
            print("No expenses yet")
        else:
            for position in range(len(expenses_name)):
                print(str(position + 1) + ".", expenses_name[position], "-", amounts[position])

    elif choice == "3":
        if len(amounts) == 0:
            print("No expenses yet")
        else:
            total = sum(amounts)
            print("Total spent:", total)

    elif choice == "4":
        if len(expenses_name) == 0:
            print("No expenses yet")
        else:
            for position in range(len(expenses_name)):
                print(str(position + 1) + ".", expenses_name[position], "-", amounts[position])
            try:
                number = int(input("Which number to delete? "))
                if 1 <= number <= len(expenses_name):
                    expenses_name.pop(number - 1)
                    amounts.pop(number - 1)
                    print("Deleted")
                else:
                    print("Invalid number")
            except ValueError:
                print("Please enter a number")

    elif choice == "5":
        print("Goodbye!")
        break

    else:
        print("Invalid choice")