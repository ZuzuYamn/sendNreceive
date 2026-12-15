import sys


def get_morse_table() -> dict:
    """Return the dictionary mapping each supported character to Morse."""
    return {
        " ": "/",
        "A": ".-", "B": "-...", "C": "-.-.", "D": "-..", "E": ".",
        "F": "..-.", "G": "--.", "H": "....", "I": "..", "J": ".---",
        "K": "-.-", "L": ".-..", "M": "--", "N": "-.", "O": "---",
        "P": ".--.", "Q": "--.-", "R": ".-.", "S": "...", "T": "-",
        "U": "..-", "V": "...-", "W": ".--", "X": "-..-", "Y": "-.--",
        "Z": "--..",
        "0": "-----", "1": ".----", "2": "..---", "3": "...--",
        "4": "....-", "5": ".....", "6": "-....", "7": "--...",
        "8": "---..", "9": "----.",
    }


def encode_to_morse(text: str) -> str:
    """Encode text into Morse code, separating each character by a space."""
    table = get_morse_table()
    if any(char.upper() not in table for char in text):
        raise AssertionError("the arguments are bad")
    return " ".join(table[char.upper()] for char in text)


def main():
    """Read one string argument and print its Morse code."""
    try:
        if len(sys.argv) != 2:
            raise AssertionError("the arguments are bad")
        print(encode_to_morse(sys.argv[1]))
    except AssertionError as error:
        print(f"AssertionError: {error}")


if __name__ == "__main__":
    main()
