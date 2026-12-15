import numpy as np


def check_index(value: int, name: str) -> None:
    """Check that value is a real int (bool refused)."""
    if isinstance(value, bool) or not isinstance(value, int):
        raise TypeError(f"{name} must be an int")


def check_family(family: list) -> None:
    """Check that family is a non-empty 2D list of ints/floats.

    Every row must be a list and all the rows must have the same size.
    """
    if not isinstance(family, list):
        raise TypeError("family must be a list")
    if len(family) == 0:
        raise ValueError("family must not be empty")
    for row in family:
        if not isinstance(row, list):
            raise TypeError("family must be a list of lists")
        if len(row) != len(family[0]):
            raise ValueError("all the rows must have the same size")
        for value in row:
            if isinstance(value, bool) or not isinstance(value, (int, float)):
                raise TypeError("family must only contain int or float")


def slice_me(family: list, start: int, end: int) -> list:
    """Print the shape of a 2D list, then return it sliced [start:end].

    The new shape is printed as well. Raises TypeError or ValueError
    if the arguments are invalid.
    """
    check_family(family)
    check_index(start, "start")
    check_index(end, "end")
    array = np.array(family)
    print(f"My shape is : {array.shape}")
    sliced = array[start:end]
    print(f"My new shape is : {sliced.shape}")
    return sliced.tolist()


def main() -> None:
    """Run the subject example, then a few error cases."""
    family = [[1.80, 78.4],
              [2.15, 102.7],
              [2.10, 98.5],
              [1.88, 75.2]]
    try:
        print(slice_me(family, 0, 2))
        print(slice_me(family, 1, -2))
    except (TypeError, ValueError) as error:
        print(f"Error: {error}")
    bad_calls = [("family", 0, 1), ([[1, 2], [3]], 0, 1),
                 ([[1, "a"]], 0, 1), (family, "0", 2), ([1, 2], 0, 1)]
    for bad_family, start, end in bad_calls:
        try:
            slice_me(bad_family, start, end)
        except (TypeError, ValueError) as error:
            print(f"Error: {error}")


if __name__ == "__main__":
    main()
