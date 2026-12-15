import sys


def parse_number(arguments: list) -> int:
    """Return the integer in arguments, or raise AssertionError."""
    if len(arguments) > 1:
        raise AssertionError("more than one argument is provided")
    try:
        return int(arguments[0])
    except ValueError:
        raise AssertionError("argument is not an integer") from None


def main():
    """Print whether the integer argument is even or odd."""
    if len(sys.argv) < 2:
        return
    try:
        number = parse_number(sys.argv[1:])
    except AssertionError as error:
        print(f"AssertionError: {error}")
        return
    if number % 2 == 0:
        print("I'm Even.")
    else:
        print("I'm Odd.")


if __name__ == "__main__":
    main()
