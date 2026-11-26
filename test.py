"""Simple interactive calculator.

Run:  python calculator.py
"""


def add(a, b):
    return a + b


def subtract(a, b):
    return a - b


def multiply(a, b):
    return a * b


def divide(a, b):
    if b == 0:
        raise ZeroDivisionError("Cannot divide by zero.")
    return a / b


def power(a, b):
    return a ** b


def modulo(a, b):
    if b == 0:
        raise ZeroDivisionError("Cannot take modulo by zero.")
    return a % b


OPERATIONS = {
    "1": ("+", "Add", add),
    "2": ("-", "Subtract", subtract),
    "3": ("*", "Multiply", multiply),
    "4": ("/", "Divide", divide),
    "5": ("^", "Power", power),
    "6": ("%", "Modulo", modulo),
}


def get_number(prompt):
    """Keep asking until the user enters a valid number."""
    while True:
        text = input(prompt).strip()
        try:
            return float(text)
        except ValueError:
            print("  That's not a valid number. Try again.")


def format_number(x):
    """Show 5.0 as 5, but keep decimals when needed."""
    return str(int(x)) if float(x).is_integer() else str(round(x, 10))


def show_menu():
    print("\n===== Calculator =====")
    for key, (symbol, name, _) in OPERATIONS.items():
        print(f"  {key}. {name} ({symbol})")
    print("  q. Quit")


def main():
    print("Welcome to the simple calculator!")
    while True:
        show_menu()
        choice = input("Choose an operation: ").strip().lower()

        if choice in ("q", "quit", "exit"):
            print("Goodbye!")
            break

        if choice not in OPERATIONS:
            print("  Invalid choice. Please pick 1-6 or q.")
            continue

        symbol, _, func = OPERATIONS[choice]
        a = get_number("Enter first number: ")
        b = get_number("Enter second number: ")

        try:
            result = func(a, b)
            print(f"\n  {format_number(a)} {symbol} {format_number(b)} = {format_number(result)}")
        except (ZeroDivisionError, OverflowError) as e:
            print(f"  Error: {e}")


if __name__ == "__main__":
    try:
        main()
    except (KeyboardInterrupt, EOFError):
        print("\nGoodbye!")
