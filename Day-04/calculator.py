from math_functions import add, subtract, multiply

try:
    a = float(input("First number: "))
    b = float(input("Second number: "))
    choice = input("Choose +, - or *: ")

    if choice == "+":
        print(add(a, b))
    elif choice == "-":
        print(subtract(a, b))
    elif choice == "*":
        print(multiply(a, b))
    else:
        print("Invalid choice")
except ValueError:
    print("Please enter a valid number.")