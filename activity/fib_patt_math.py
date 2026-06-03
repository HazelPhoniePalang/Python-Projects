def fibonacci():
    n = int(input("Input how many terms: "))

    n1, n2 = 0, 1

    for i in range(n):
        print(n1, end =" ")
        n1, n2 = n2, n1 + n2
    print()

def create_pattern():
    rows = int(input("Input how many rows: "))

    for i in range(1, rows + 1):
        print("*" * i)
    print()

def two_num():
    num1 = int(input("Input the first number: "))
    num2 = int(input("Input the second number: "))

    total = num1 + num2
    diff = num1 - num2
    product = num1 * num2
    quotient = num1 / num2

    print(f"Sum: {total}")
    print(f"Difference: {diff}")
    print(f"Product: {product}")
    print(f"Quotient: {quotient}")
    print()

def main():
    while True:
        print("Main Menu")
        print("1. Fibonacci")
        print("2. Create Pattern")
        print("3. Compute Two numbers")
        print("4. Exit")
        print("------------------------")
        choice = int(input("Input your choice: "))

        if choice == 1:
            fibonacci()
        elif choice == 2:
            create_pattern()
        elif choice == 3:
            two_num()
        elif choice == 4:
            print("Thank you for using this program")
            break
        else:
            print("Invalid choice")

if __name__ == "__main__":
    main()
