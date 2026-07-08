correct_pin = "2404"
balance = 5000


def check_balance():
    print(f"Your current balance is: {balance}")


def deposit():
    global balance
    amount = float(input("Enter amount to deposit: "))
    if amount > 0:
        balance += amount
        print("Amount deposited successfully.")

    else:
        print("Invalid amount.")


def withdraw():
    global balance
    amount = float(input("Enter amount to withdraw: "))
    if amount <= 0:
        print("Invalid amount.")
    elif amount > balance:
        print("Insufficient balance.")
    else:
        balance -= amount
        print("Please collect your cash.")


def atm_menu():
    while True:
        print("\n--- ATM Menu ---")
        print("1. Check Balance")
        print("2. Deposit")
        print("3. Withdraw")
        print("4. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            check_balance()
        elif choice == "2":
            deposit()
        elif choice == "3":
            withdraw()
        elif choice == "4":
            print("Thank you for using ATM.")
            break
        else:
            print("Invalid choice. Try again.")


def login():
    attempts = 3
    while attempts > 0:
        pin = input("Enter your PIN: ")
        if pin == correct_pin:
            print("Login successful!")
            atm_menu()
            return
        else:
            attempts -= 1
            print(f"Wrong PIN. Attempts left: {attempts}")

    print("Account blocked due to too many wrong attempts.")

login()