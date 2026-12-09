def is_palindrome(text: str) -> bool:
    """Return True if text is a palindrome."""

    cleaned_text = text.lower()
    reversed_text = cleaned_text[::-1]

    return cleaned_text == reversed_text


def main():
    word = input("Enter a word: ")

    if is_palindrome(word):
        print("Palindrome")
    else:
        print("Not a palindrome")


if __name__ == "__main__":
    main()
