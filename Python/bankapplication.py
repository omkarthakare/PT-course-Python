# Banking Application using while loop and elif statements
Balance = 10000
while True:
    choice = input("Enter 'w' to withdraw or 'd' to deposit or 'q' to exit: ")

    if choice == 'w':
        amount = int(input("Enter the amount to withdraw: "))
        if amount > Balance:
            print("Insufficient balance.")
        else:
            Balance -= amount
            print("Withdrawal successful. New balance is:", Balance)

    elif choice == 'd':
        amount = int(input("Enter the amount to deposit: "))
        Balance += amount
        print("Deposit successful. New balance is:", Balance)


    elif choice == 'q':
        print("Exiting the program.")
        break

    else:
        print("Invalid choice. Please enter 'w' to withdraw or 'd' to deposit.")