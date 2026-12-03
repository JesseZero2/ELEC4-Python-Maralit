# Full Name: Jessie B. Maralit
# Section: IV-BSIT A
# Activity: P6 - Recursion Toolkit
# Date: December 3, 2026


# Base case: 0! is 1.
# Recursive call: factorial(n - 1).
def factorial(n):
    if n == 0:
        return 1
    return n * factorial(n - 1)


# Base cases: term 1 is 0, and term 2 is 1.
# Recursive calls: fibonacci(n - 1) and fibonacci(n - 2).
def fibonacci(n):
    if n == 1:
        return 0
    if n == 2:
        return 1
    return fibonacci(n - 1) + fibonacci(n - 2)


# Base case: the sum from 1 to 0 is 0.
# Recursive call: sum_numbers(n - 1).
def sum_numbers(n):
    if n == 0:
        return 0
    return n + sum_numbers(n - 1)


# Base cases: an empty list gives False; a matching first item gives True.
# Recursive call: search the remaining items using search(items[1:], target).
def search(items, target):
    if not items:
        return False
    if items[0] == target:
        return True
    return search(items[1:], target)


def read_number(prompt, minimum, maximum):
    while True:
        try:
            number = int(input(prompt))
            if minimum <= number <= maximum:
                return number
            print(f"Please enter a whole number from {minimum} to {maximum}.")
        except ValueError:
            print("Invalid input. Please enter a whole number.")


def main():
    print("Prepared by: Jessie B. Maralit | IV-BSIT A")

    while True:
        print("\n=== RECURSION TOOLKIT ===")
        print("1. Factorial")
        print("2. Fibonacci")
        print("3. Sum of Numbers")
        print("4. Recursive Search")
        print("5. Exit")

        choice = input("Choose (1-5): ").strip()

        if choice == "1":
            n = read_number("Enter a number (0-100): ", 0, 100)
            print(f"Factorial of {n} = {factorial(n)}")
        elif choice == "2":
            n = read_number("How many Fibonacci terms (1-20)? ", 1, 20)
            sequence = [fibonacci(i) for i in range(1, n + 1)]
            print("First", n, "terms:", ", ".join(str(term) for term in sequence))
            print(f"{n}th Fibonacci number = {fibonacci(n)}")
        elif choice == "3":
            n = read_number("Enter a number (0-100): ", 0, 100)
            print(f"Sum from 1 to {n} = {sum_numbers(n)}")
        elif choice == "4":
            text = input("Enter items separated by commas: ")
            items = [item.strip() for item in text.split(",") if item.strip()]
            if not items:
                print("Please enter at least one item.")
                continue
            target = input("Enter item to search: ").strip()
            if not target:
                print("Search target cannot be empty.")
                continue
            print("Target found:", search(items, target))
        elif choice == "5":
            print("Thank you! Goodbye.")
            break
        else:
            print("Invalid menu choice. Please choose 1 to 5.")


if __name__ == "__main__":
    main()
