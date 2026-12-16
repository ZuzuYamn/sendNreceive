"""Compare the population of the campus country with France."""

from pathlib import Path

import matplotlib.pyplot as plt
from matplotlib.ticker import FuncFormatter

from load_csv import load


def parse_value(raw) -> float:
    """Convert a cell such as 3280000, '1.2k' or '60M' to a float.

    Args:
        raw: Cell value read from the CSV file.

    Returns:
        The numeric value, or NaN if the cell cannot be converted.
    """
    text = str(raw).strip().replace(",", "")
    multipliers = {"k": 1e3, "m": 1e6, "b": 1e9}
    factor = 1.0
    if text and text[-1].lower() in multipliers:
        factor = multipliers[text[-1].lower()]
        text = text[:-1]
    try:
        return float(text) * factor
    except ValueError:
        return float("nan")


def plot_country(dataset, country: str, years: list[str]) -> None:
    """Plot the population of one country over the given years.

    Args:
        dataset: Population dataset (country column + year columns).
        country: Name of the country to plot.
        years: Year columns to plot.
    """
    rows = dataset[dataset["country"] == country]
    if rows.empty:
        print(f"Country '{country}' not found in the dataset.")
        return
    values = [parse_value(value) for value in rows.iloc[0][years]]
    plt.plot([int(year) for year in years], values, label=country)


def main() -> None:
    """Plot the population of the campus country against France."""
    folder = Path(__file__).resolve().parent
    dataset = load(str(folder / "population_total.csv"))
    if dataset is None:
        return
    years = [col for col in dataset.columns[1:] if 1800 <= int(col) <= 2050]
    plot_country(dataset, "Lebanon", years)
    plot_country(dataset, "France", years)
    millions = FuncFormatter(lambda value, _: f"{value / 1e6:.0f}M")
    plt.gca().yaxis.set_major_formatter(millions)
    plt.title("Population Projections")
    plt.xlabel("Year")
    plt.ylabel("Population")
    plt.legend()
    plt.show()


if __name__ == "__main__":
    main()
