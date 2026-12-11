"""Level: Difficult
Task: ATM menu with balance, deposit and withdrawal."""

balance = 5000.0
while True:
    print("\n1. Balance  2. Deposit  3. Withdraw  4. Exit")
    choice = input("Choose: ")
    if choice == "1":
        print(f"Balance: Rs. {balance:.2f}")
    elif choice == "2":
        amount = float(input("Deposit amount: "))
        if amount > 0:
            balance += amount
            print("Deposit successful")
        else:
            print("Enter a positive amount")
    elif choice == "3":
        amount = float(input("Withdrawal amount: "))
        if amount <= 0:
            print("Enter a positive amount")
        elif amount > balance:
            print("Insufficient balance")
        else:
            balance -= amount
            print("Withdrawal successful")
    elif choice == "4":
        print("Thank you")
        break
    else:
        print("Invalid choice")
