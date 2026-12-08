def check_odd_even(number: int) -> str:
    """Return 'Even' if the number is even, otherwise 'Odd'."""
    if number % 2 == 0:
        return "Even"
    return "Odd"


def main():
    print("--- Odd or Even Checker ---")
    user_input = input("Enter a number: ")

    try:
        number = int(user_input)
    except ValueError:
        print(f"'{user_input}' is not a valid integer.")
        return

    print(f"{number} is {check_odd_even(number)}.")


if __name__ == "__main__":
    main()
