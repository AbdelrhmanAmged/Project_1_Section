import math


def add(a, b):
    return a + b


def subtract(a, b):
    return a - b


def multiply(a, b):
    return a * b


def divide(a, b):
    if b == 0:
        raise ValueError("Cannot divide by zero")
    return a / b


def power(a, b):
    return a ** b


def sqrt(a):
    if a < 0:
        raise ValueError("Cannot take square root of a negative number")
    return math.sqrt(a)


def is_prime(n):
    if n < 2:
        return False
    for i in range(2, int(math.sqrt(n)) + 1):
        if n % i == 0:
            return False
    return True


def factorial(n):
    if n < 0:
        raise ValueError("Factorial is not defined for negative numbers")
    return math.factorial(n)


def fibonacci(n):
    sequence = []
    a, b = 0, 1
    for _ in range(n):
        sequence.append(a)
        a, b = b, a + b
    return sequence


def read_number(prompt):
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("Please enter a valid number.")


def calculator_menu():
    operations = {
        "1": ("Add", add),
        "2": ("Subtract", subtract),
        "3": ("Multiply", multiply),
        "4": ("Divide", divide),
        "5": ("Power", power),
    }
    while True:
        print("\n--- Calculator ---")
        for key, (name, _) in operations.items():
            print(f"{key}. {name}")
        print("6. Square root")
        print("7. Is prime?")
        print("8. Factorial")
        print("9. Fibonacci")
        print("0. Exit")
        choice = input("Choose: ").strip()

        try:
            if choice == "0":
                return
            elif choice in operations:
                a = read_number("First number: ")
                b = read_number("Second number: ")
                print("Result:", operations[choice][1](a, b))
            elif choice == "6":
                print("Result:", sqrt(read_number("Number: ")))
            elif choice == "7":
                n = int(read_number("Number: "))
                print(n, "is prime" if is_prime(n) else "is not prime")
            elif choice == "8":
                print("Result:", factorial(int(read_number("Number: "))))
            elif choice == "9":
                print(fibonacci(int(read_number("How many terms: "))))
            else:
                print("Invalid choice.")
        except ValueError as error:
            print("Error:", error)


if __name__ == "__main__":
    calculator_menu()
