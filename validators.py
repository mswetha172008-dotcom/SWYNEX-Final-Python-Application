from datetime import datetime

PRIORITIES = ("High", "Medium", "Low")


def get_text(prompt):
    """Ask until a non-empty text is entered."""
    while True:
        value = input(prompt).strip()
        if value:
            return value
        print("This field cannot be empty.")


def get_priority(prompt="Priority (High/Medium/Low): "):
    """Ask until a valid priority is entered."""
    while True:
        value = input(prompt).strip().capitalize()
        if value in PRIORITIES:
            return value
        print("Please enter High, Medium or Low.")


def get_date(prompt="Due date (YYYY-MM-DD): "):
    """Ask until a valid date is entered."""
    while True:
        value = input(prompt).strip()
        try:
            datetime.strptime(value, "%Y-%m-%d")
            return value
        except ValueError:
            print("Invalid date. Use the format YYYY-MM-DD.")


def get_number(prompt, minimum, maximum):
    """Ask until a number within the range is entered."""
    while True:
        try:
            number = int(input(prompt))
        except ValueError:
            print("Please enter a valid number.")
            continue
        if minimum <= number <= maximum:
            return number
        print(f"Enter a number between {minimum} and {maximum}.")
