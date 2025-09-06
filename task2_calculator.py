# task2_calculator.py
# Advanced Calculator with More Operations

import math

def calculator():
    while True:
        print("\n--- 🔢 Advanced Calculator ---")
        print("1. Addition\n2. Subtraction\n3. Multiplication\n4. Division")
        print("5. Power\n6. Square Root\n7. Exit")

        try:
            choice = int(input("Choose operation: "))

            if choice == 7:
                print("👋 Exiting Calculator.")
                break

            if choice in [1, 2, 3, 4, 5]:
                a = float(input("Enter first number: "))
                b = float(input("Enter second number: "))

                if choice == 1:
                    print(f"Result: {a + b}")
                elif choice == 2:
                    print(f"Result: {a - b}")
                elif choice == 3:
                    print(f"Result: {a * b}")
                elif choice == 4:
                    print(f"Result: {a / b if b != 0 else 'Error: Division by Zero'}")
                elif choice == 5:
                    print(f"Result: {a ** b}")

            elif choice == 6:
                a = float(input("Enter number: "))
                print(f"Square Root: {math.sqrt(a)}" if a >= 0 else "Error: Negative number")

            else:
                print("⚠ Invalid choice.")

        except ValueError:
            print("⚠ Please enter valid numbers!")

if __name__ == "__main__":
    calculator()
