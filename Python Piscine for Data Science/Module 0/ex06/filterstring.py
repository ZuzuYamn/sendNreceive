import sys


def parse_arguments(arguments: list) -> tuple:
    """Return (text, minimum_length), or raise AssertionError if invalid."""
    if len(arguments) != 2:
        raise AssertionError("the arguments are bad")
    text, number = arguments
    try:
        minimum = int(number)
    except ValueError:
        raise AssertionError("the arguments are bad") from None
    return text, minimum


def make_length_check(minimum: int):
    """Return a function telling whether a word is longer than minimum."""
    return lambda word: len(word) > minimum


def long_words(text: str, minimum: int) -> list:
    """Return the words of text that are longer than minimum characters."""
    is_long = make_length_check(minimum)
    return [word for word in text.split() if is_long(word)]


def main():
    """Read the two arguments and print the long words."""
    try:
        text, minimum = parse_arguments(sys.argv[1:])
    except AssertionError as error:
        print(f"AssertionError: {error}")
        return
    print(long_words(text, minimum))


if __name__ == "__main__":
    main()
