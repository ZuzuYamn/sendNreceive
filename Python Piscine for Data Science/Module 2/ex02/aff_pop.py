"""Compare the population of the campus country with another country."""

import matplotlib.pyplot as plt
import pandas as pd
from matplotlib.axes import Axes
from matplotlib.ticker import FuncFormatter

from load_csv import load


def select_years(dataset: pd.DataFrame, first: int, last: int) -> list[str]:
    """Return the year columns comprised between two years, inclusive.

    Args:
        dataset: Dataset whose first column is the country name.
        first: First year to keep.
        last: Last year to keep.

    Returns:
        The column names of the selected years, in their original order.
    """
    return [
        str(column)
        for column in dataset.columns[1:]
        if first <= int(column) <= last
    ]


def plot_country(
    axis: Axes,
    dataset: pd.DataFrame,
    country: str,
    years: list[str],
) -> bool:
    """Plot the population of a country over the given years.

    Args:
        axis: Matplotlib axis to draw on.
        dataset: Population dataset (country column + year columns).
        country: Name of the country to plot.
        years: Year columns to plot.

    Returns:
        True if the country was plotted, False if it was not found.
    """
    rows = dataset[dataset["country"] == country]
    if rows.empty:
        print(f"Error: country '{country}' not found in the dataset.")
        return False
    values = rows.iloc[0][years].astype(float)
    axis.plot([int(year) for year in years], values, label=country)
    return True


def format_millions(value: float, _position: int) -> str:
    """Format a population value in millions, for example 60M.

    Args:
        value: Population value to format.
        _position: Tick position provided by matplotlib (unused).

    Returns:
        The formatted population string.
    """
    return f"{value / 1_000_000:.0f}M"


def main() -> None:
    """Plot the population of the campus country against France."""
    dataset = load("population_total.csv")
    if dataset is None:
        return
    years = select_years(dataset, 1800, 2050)
    figure, axis = plt.subplots()
    plot_country(axis, dataset, "Lebanon", years)
    plot_country(axis, dataset, "France", years)
    axis.set_title("Population Projections")
    axis.set_xlabel("Year")
    axis.set_ylabel("Population")
    axis.yaxis.set_major_formatter(FuncFormatter(format_millions))
    axis.legend()
    figure.tight_layout()
    plt.show()


if __name__ == "__main__":
    main()
