"""Q4. Write a menu-driven banking application using a while loop that allows users to deposit, withdraw, check
balance, and exit only when the user chooses the exit option."""
balance = 1000

while True:
    print("\n1. Deposit - Q4.Banking_Application.py:6")
    print("2. Withdraw - Q4.Banking_Application.py:7")
    print("3. Check Balance - Q4.Banking_Application.py:8")
    print("4. Exit - Q4.Banking_Application.py:9")

    choice = int(input("Enter choice: "))

    if choice == 1:
        amount = float(input("Enter amount: "))
        balance += amount
        print("Amount Deposited - Q4.Banking_Application.py:16")

    elif choice == 2:
        amount = float(input("Enter amount: "))

        if amount <= balance:
            balance -= amount
            print("Amount Withdrawn - Q4.Banking_Application.py:23")
        else:
            print("Insufficient Balance - Q4.Banking_Application.py:25")

    elif choice == 3:
        print("Balance: - Q4.Banking_Application.py:28", balance)

    elif choice == 4:
        print("Thank You - Q4.Banking_Application.py:31")
        break

    else:
        print("Invalid Choice - Q4.Banking_Application.py:35")


        //Output:
        //1. Deposit - Q4.Banking_Application.py:39
        //2. Withdraw - Q4.Banking_Application.py:40    