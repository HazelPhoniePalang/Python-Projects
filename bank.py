def show_balance(balance):
    print("\n----------------------------")
    print(f"Your balance is ${balance:.2f}")
    print("----------------------------\n")

def deposit():
    amount = float(input("Enter the amount you want to deposit: "))

    if amount > 0:
        print("\n----------------------------")
        print(f"Your deposit is ${amount:.2f}")
        print("----------------------------\n")
        return amount
    else:
        print("\n----------------------------")
        print("Deposit cannot be negative")
        print("----------------------------\n")
        return amount
def withdraw(balance):
    amount = float(input("Enter the amount you want to withdraw: "))

    if amount > balance:
        print("\n----------------------------")
        print("Insufficient Funds")
        print("----------------------------\n")
        return 0
    elif amount < 0:
        print("Amount must be greater than 0")
        print("-----------------------------\n")
        return 0
    else:
        print("\n----------------------------")
        print(f"You have withdrawn ${amount:.2f}")
        print("-----------------------------\n")

        return amount

def main():
    balance = 0
    is_running = True
    while is_running:
        print("-----------------------------")
        print("Banking Progam")
        print("1. Show Balance")
        print("2. Deposit")
        print("3. Withdraw")
        print("4. Exit")

        choice = input("\nEnter your choice: ")

        if choice == "1":
            show_balance(balance)
        elif choice == "2":
            balance += deposit()
        elif choice == "3":
            balance -= withdraw(balance)
        elif choice == "4":
            is_running = False
        else:
            print("\n-----------------------------")
            print("Invalid choice")
            print("----------------------------\n")

    print("Thank You")


if __name__ =='__main__':
    main()