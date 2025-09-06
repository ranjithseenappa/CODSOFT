# task3_password_generator.py
# Secure Password Generator with Custom Options

import random
import string

def generate_password(length=12, strong=True):
    if strong:
        characters = string.ascii_letters + string.digits + string.punctuation
    else:
        characters = string.ascii_letters + string.digits

    # Ensure uniqueness if length < available characters
    if length > len(characters):
        length = len(characters)

    return "".join(random.sample(characters, length))

def main():
    print("\n--- 🔐 Secure Password Generator ---")
    try:
        length = int(input("Enter password length: "))
        strong = input("Strong password? (y/n): ").lower() == "y"

        password = generate_password(length, strong)
        print(f"Generated Password: {password}")
    except ValueError:
        print("⚠ Invalid input, please enter a number.")

if __name__ == "__main__":
    main()
