def is_palindrome(text: str) -> bool:
    """
    Check if a given string is a palindrome.
    Ignores casing, whitespace, and punctuation.
    """
    # Normalize by keeping only alphanumeric characters in lowercase
    cleaned = "".join(char.lower() for char in str(text) if char.isalnum())
    return cleaned == cleaned[::-1]


def main():
    print("--- Palindrome Checker ---")
    user_input = input("Enter a word, number, or phrase: ")
    
    if is_palindrome(user_input):
        print(f"'{user_input}' is a palindrome!")
    else:
        print(f"'{user_input}' is NOT a palindrome.")


if __name__ == "__main__":
    main()
