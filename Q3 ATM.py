balance = 0.0

while True:
    print("\n===== MENU =====")
    print("1. Check Balance")
    print("2. Deposit Money")
    print("3. Withdraw Money")
    print("4. Exit")

    item = input("Enter your choice (1-4): ")

    match item:
        case '1':
            print(f"Your current balance is: {balance}")

        case '2':
            amount = float(input("Enter amount to deposit: "))
            if amount > 0:
                balance += amount
                print(f"{amount} deposited successfully.")
            else:
                print("Invalid amount!")

        case '3':
            amount = float(input("Enter amount to withdraw: "))
            if amount > balance:
                print("Insufficient balance!")
            elif amount <= 0:
                print("Invalid amount!")
            else:
                balance -= amount
                print(f"{amount} withdrawn successfully.")

        case '4':
            print("Thank you for using the system. Goodbye!")
            break

        case _:
            print("Invalid choice! Please select from 1 to 4.")