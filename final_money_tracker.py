print("Welcome to money tracker")

while True:
    try:
        total_pocketmoney = int(input("Enter your monthly pocket money: "))
        if total_pocketmoney > 0:
            break
        print("Pocket money must be above zero")
    except ValueError:
        print("Please enter a number, like 5000")

food_expense = int(input("Enter your monthly food expense: "))

personal_expense = int(input("Enter your monthly personal expense: "))

other_expense = int(input("Enter your monthly other expense: "))

total_expense = food_expense + personal_expense + other_expense

amount_remaining = total_pocketmoney - total_expense

percent_spent = (total_expense / total_pocketmoney) * 100

print("Total pocket money:", total_pocketmoney)
print("Total expense:", total_expense)
print("Amount left:", amount_remaining)
print("You spent", round(percent_spent, 1), "% of your monthly pocket money")

if amount_remaining >= 0:
    print("You are within budget")
else:
    extra_expense = total_expense - total_pocketmoney
    print("You overspent this month by", extra_expense)