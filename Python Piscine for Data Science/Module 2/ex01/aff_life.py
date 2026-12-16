"""Draw the life expectancy curve of the campus country."""

import matplotlib.pyplot as plt
import pandas as pd

from load_csv import load


def plot_life_expectancy(dataset: pd.DataFrame, country: str) -> bool:
    """Plot the life expectancy of a country against the years.

    Args:
        dataset: Life expectancy dataset (country column + year columns).
        country: Name of the country to plot.

    Returns:
        True if the country was plotted, False if it was not found.
    """
    rows = dataset[dataset["country"] == country]
    if rows.empty:
        print(f"Error: country '{country}' not found in the dataset.")
        return False
    years = [int(column) for column in dataset.columns[1:]]
    values = rows.iloc[0, 1:].astype(float)
    figure, axis = plt.subplots()
    axis.plot(years, values, label=country)
    axis.set_title(f"{country} Life expectancy Projections")
    axis.set_xlabel("Year")
    axis.set_ylabel("Life expectancy")
    axis.legend()
    figure.tight_layout()
    return True


def main() -> None:
    """Load the life expectancy data and plot the campus country."""
    dataset = load("life_expectancy_years.csv")
    if dataset is None:
        return
    if plot_life_expectancy(dataset, "Lebanon"):
        plt.show()


if __name__ == "__main__":
    main()
