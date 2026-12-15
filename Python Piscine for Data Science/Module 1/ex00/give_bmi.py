import numpy as np


def check_numbers(values: list, name: str) -> None:
    """Check that values is a list of finite ints or floats (bool refused)."""
    if not isinstance(values, list):
        raise TypeError(f"{name} must be a list")
    for value in values:
        if isinstance(value, bool) or not isinstance(value, (int, float)):
            raise TypeError(f"{name} must only contain int or float")
        if not np.isfinite(value):
            raise ValueError(f"{name} must only contain finite numbers")


def give_bmi(height: list[int | float],
             weight: list[int | float]) -> list[int | float]:
    """Return the BMI (weight / height ** 2) of each height/weight pair.

    Raises TypeError if the inputs are not lists of int/float, and
    ValueError if the lists differ in size or hold non-positive values.
    """
    check_numbers(height, "height")
    check_numbers(weight, "weight")
    if len(height) != len(weight):
        raise ValueError("height and weight must have the same size")
    heights = np.array(height, dtype=float)
    weights = np.array(weight, dtype=float)
    if np.any(heights <= 0) or np.any(weights <= 0):
        raise ValueError("height and weight must be strictly positive")
    return (weights / heights ** 2).tolist()


def apply_limit(bmi: list[int | float], limit: int) -> list[bool]:
    """Return a list of booleans, True when the BMI is above the limit.

    Raises TypeError if bmi is not a list of int/float or if the limit
    is not a number.
    """
    check_numbers(bmi, "bmi")
    if isinstance(limit, bool) or not isinstance(limit, (int, float)):
        raise TypeError("limit must be an int")
    return (np.array(bmi, dtype=float) > limit).tolist()


def main() -> None:
    """Run the subject example, then a few error cases."""
    height = [2.71, 1.15]
    weight = [165.3, 38.4]
    try:
        bmi = give_bmi(height, weight)
        print(bmi, type(bmi))
        print(apply_limit(bmi, 26))
    except (TypeError, ValueError) as error:
        print(f"Error: {error}")
    bad_inputs = [([1.7, 1.8], [70]), ([1.7, "a"], [70, 80]), ("1.7", [70])]
    for bad_height, bad_weight in bad_inputs:
        try:
            give_bmi(bad_height, bad_weight)
        except (TypeError, ValueError) as error:
            print(f"Error: {error}")
    try:
        apply_limit([22.5, 29.0], "26")
    except (TypeError, ValueError) as error:
        print(f"Error: {error}")


if __name__ == "__main__":
    main()
