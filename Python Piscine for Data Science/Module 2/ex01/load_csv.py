"""Load a CSV dataset into a pandas DataFrame."""

import pandas as pd


def load(path: str) -> pd.DataFrame | None:
    """Load a CSV file, print its dimensions and return the dataset.

    Args:
        path: Path to the CSV file to load.

    Returns:
        The loaded dataset, or None if the path or the file is invalid.
    """
    if not isinstance(path, str) or not path.endswith(".csv"):
        print("Error: the path must be a string ending with '.csv'.")
        return None
    try:
        dataset = pd.read_csv(path)
    except (OSError, ValueError) as error:
        print(f"Error: could not load '{path}': {error}")
        return None
    print(f"Loading dataset of dimensions {dataset.shape}")
    return dataset


def main() -> None:
    """Load the life expectancy dataset and display it."""
    dataset = load("life_expectancy_years.csv")
    if dataset is not None:
        print(dataset)


if __name__ == "__main__":
    main()
