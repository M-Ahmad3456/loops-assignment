balance = 10000
history = []

while True:
    print("\n===== ATM MENU =====")
    print("1. Deposit")
    print("2. Withdraw")
    print("3. Check Balance")
    print("4. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        amount = float(input("Enter deposit amount: "))
        balance += amount
        history.append(f"Deposited: {amount}")
        print("Amount deposited successfully!")

    elif choice == "2":
        amount = float(input("Enter withdrawal amount: "))

        if amount > balance:
            print("Insufficient balance")
        else:
            balance -= amount
            history.append(f"Withdrawn: {amount}")
            print("Withdrawal successful!")

    elif choice == "3":
        print("Your current balance is:", balance)

    elif choice == "4":
        print("\n===== TRANSACTION HISTORY =====")
        print(history)
        print("Thank you for using our ATM!")
        break

    else:
        print("Invalid choice! Please try again.")