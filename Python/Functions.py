# Simple banking system with deposit and withdraw functions

Balance = 10000

def show_balance(Balance):
    print("Current balance is:", Balance)


def deposit(Balance):
    amount = int(input("Enter the amount to deposit: "))
    Balance += amount
    print("Deposit successful. New balance is:", Balance)
    return Balance


def withdraw(Balance):
    amount = int(input("Enter the amount to withdraw: "))

    if amount > Balance:
        print("Insufficient balance.")
    else:
        Balance -= amount
        print("Withdrawal successful. New balance is:", Balance)

    return Balance


while True:
    try:
        choice = input("Enter 's' to show balance, 'w' to withdraw, 'd' to deposit or 'q' to exit: ")

        if choice == 's':
            show_balance(Balance)

        elif choice == 'w':
            Balance = withdraw(Balance)

        elif choice == 'd':
            Balance = deposit(Balance)

        elif choice == 'q':
            print("Exiting the program.")
            break

        else:
            print("Invalid choice. Please enter 's', 'w', 'd' or 'q'.")

    except ValueError:
        print("Invalid input. Please enter a valid number.")
