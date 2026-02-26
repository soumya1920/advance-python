account_balance = 0
history = []
user_password = "bank"

def check_password(entered_pass):
    if entered_pass == user_password:
        return True
    else:
        return False

def deposit_money():
    global account_balance
    amount = int(input("Enter amount to deposit: "))
    account_balance = account_balance + amount
    history.append(f"Deposited ₹{amount}")
    print("Deposit successful")

def withdraw_money():
    global account_balance
    amount = int(input("Enter amount to withdraw: "))
    if amount > account_balance:
        print("Insufficient balance")
    else:
        account_balance = account_balance - amount
        history.append(f"Withdrawn ₹{amount}")
        print("Withdrawal successful")

def show_balance():
    print("Current Balance:", account_balance)

def show_history():
    if len(history) == 0:
        print("No transactions done yet")
    else:
        print("Transaction History:")
        for record in history:
            print(record)

while True:
    pwd = input("Enter password: ")

    if check_password(pwd):
        print("\n--- Bank Menu ---")
        print("1. Deposit")
        print("2. Withdraw")
        print("3. Check Balance")
        print("4. Transaction History")
        print("5. Exit")

        option = int(input("Choose option: "))

        if option == 1:
            deposit_money()
        elif option == 2:
            withdraw_money()
        elif option == 3:
            show_balance()
        elif option == 4:
            show_history()
        elif option == 5:
            print("Thank you for using the bank system")
            break
        else:
            print("Invalid option")

    else:
        print("Incorrect password\n")
