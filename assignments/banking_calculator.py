def deposit(balance, amount):
    if amount <= 0:
        print("Invalid amount")
        return balance
    balance = balance + amount
    print(f"Money added successfully! Available balance: {balance}")
    return balance

def withdraw(balance, amount):
    if amount <= 0:
        print("Invalid amount")
        return balance
    if amount > balance:
        print("Insufficient fund")
        return balance
    balance = balance - amount
    print(f"Amount deducted: {amount}. Available balance: {balance}")
    return balance


while True:
    try:
        balance = float(input("Opening balance: "))
        if balance >= 0:
            break
        print("Balance cannot be negative")
    except ValueError:
        print("Please enter a valid number")

while True:
    print("\n1. Deposit  \n2. Withdraw  \n3. Check balance  \n4. Exit")
    choice = input("Select: ")

    try:
        if choice == "1":
            amount = float(input("Deposit amount: "))
            balance = deposit(balance, amount)
        elif choice == "2":
            amount = float(input("Withdraw amount: "))
            balance = withdraw(balance, amount)
        elif choice == "3":
            print(f"Available balance: {balance}")
        elif choice == "4":
            break
        else:
            print("Invalid option")
    except ValueError:
        print("Please enter a valid choice")