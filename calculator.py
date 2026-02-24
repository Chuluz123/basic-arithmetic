print("Welcome to the Calculator")
print("---------------------------------")

while True:
    # Ask user for first number
    num1 = float(input("Enter the first number: "))

    # Ask user for second number
    num2 = float(input("Enter the second number: "))

    # Show menu
    print("\nChoose operation:")
    print("1 - Addition")
    print("2 - Subtraction")
    print("3 - Multiplication")
    print("4 - Division")
    print("5 - Quit")

    choice = input("Enter your choice (1/2/3/4/5): ")

    # Quit option
    if choice == "5":
        print("Goodbye!")
        break

    # Perform calculations
    if choice == "1":
        result = num1 + num2
        print("Result:", result)

    elif choice == "2":
        result = num1 - num2
        print("Result:", result)

    elif choice == "3":
        result = num1 * num2
        print("Result:", result)

    elif choice == "4":
        if num2 != 0:
            result = num1 / num2
            print("Result:", result)
        else:
            print("Error: Cannot divide by zero")

    else:
        print("Invalid choice")

    print("\n-----------------------------\n")
