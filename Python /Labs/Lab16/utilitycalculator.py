def format_number(n):
    if n is None:
        return None
    if isinstance(n, float) and n.is_integer():
        return int(n)
    return n

def add(a, b):
    return format_number(a + b)

def subtract(a, b):
    return format_number(a - b)

def multiply(a, b):
    return format_number(a * b)

def divide(a, b):
    if b == 0:
        return None
    return format_number(a / b)

def modulus(a, b):
    if b == 0:
        return None
    return format_number(a % b)

def power(base, exp=2):
    return format_number(base ** exp)

def display_menu():
    print("================================================")
    print("        ENTERPRISE MODULAR UTILITY CALCULATOR")
    print("================================================")
    print("Select an operation:")
    print("1. Addition (+)")
    print("2. Subtraction (-)")
    print("3. Multiplication (*)")
    print("4. Division (/)")
    print("5. Modulus / Remainder (%)")
    print("6. Power / Exponentiation (Default: Square)")
    print("7. View Calculation History")
    print("8. Exit")

def main():
    history = []

    while True:
        display_menu()
        choice = input("\nEnter your choice (1-8): ").strip()

        if choice == "8":
            print("\nExiting Enterprise Utility Service. Goodbye!")
            break

        elif choice == "7":
            print("\n--- Session History Ledger ---")
            if not history:
                print("No calculations performed yet.")
            else:
                for idx in range(len(history)):
                    print(str(idx + 1) + ". " + history[idx])
            print()

        elif choice in ["1", "2", "3", "4", "5"]:
            num1 = float(input("Enter first number: "))
            num2 = float(input("Enter second number: "))

            num1_s = format_number(num1)
            num2_s = format_number(num2)

            if choice == "1":
                symbol = "+"
                result = add(num1, num2)
            elif choice == "2":
                symbol = "-"
                result = subtract(num1, num2)
            elif choice == "3":
                symbol = "*"
                result = multiply(num1, num2)
            elif choice == "4":
                symbol = "/"
                result = divide(num1, num2)
            elif choice == "5":
                symbol = "%"
                result = modulus(num1, num2)

            if result is None:
                print("\n[ERROR] Division or modulus by zero is undefined.\n")
            else:
                entry = str(num1_s) + " " + symbol + " " + str(num2_s) + " = " + str(result)
                history.append(entry)
                print("\n[RESULT] " + entry + "\n")

        elif choice == "6":
            base = float(input("Enter base number: "))
            exp_raw = input("Enter exponent (press Enter to default to 2): ").strip()
            base_s = format_number(base)

            if exp_raw == "":
                result = power(base)
                entry = str(base_s) + " ^ 2 = " + str(result)
            else:
                exp = float(exp_raw)
                result = power(base, exp)
                entry = str(base_s) + " ^ " + str(format_number(exp)) + " = " + str(result)

            history.append(entry)
            print("\n[RESULT] " + entry + "\n")

        else:
            print("\n[ERROR] Invalid option selected. Please choose between 1 and 8.\n")

if __name__ == "__main__":
    main()
