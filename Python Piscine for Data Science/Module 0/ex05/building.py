import string
import sys


def count_characters(text: str) -> dict:
    """Count the upper, lower, punctuation, space and digit characters."""
    return {
        "upper": sum(1 for char in text if char.isupper()),
        "lower": sum(1 for char in text if char.islower()),
        "punctuation": sum(1 for char in text if char in string.punctuation),
        "spaces": sum(1 for char in text if char.isspace()),
        "digits": sum(1 for char in text if char.isdigit()),
    }


def get_text(arguments: list) -> str:
    """Return the text to analyse, asking the user if none was given."""
    if len(arguments) > 1:
        raise AssertionError("more than one argument is provided")
    if arguments and arguments[0]:
        return arguments[0]
    print("What is the text to count?")
    return sys.stdin.read()


def display_report(text: str) -> None:
    """Print the character statistics of text."""
    counts = count_characters(text)
    print(f"The text contains {len(text)} characters:")
    print(f"{counts['upper']} upper letters")
    print(f"{counts['lower']} lower letters")
    print(f"{counts['punctuation']} punctuation marks")
    print(f"{counts['spaces']} spaces")
    print(f"{counts['digits']} digits")


def main():
    """Read the text from the arguments or the user and report on it."""
    try:
        text = get_text(sys.argv[1:])
    except AssertionError as error:
        print(f"AssertionError: {error}")
        return
    display_report(text)


if __name__ == "__main__":
    main()
