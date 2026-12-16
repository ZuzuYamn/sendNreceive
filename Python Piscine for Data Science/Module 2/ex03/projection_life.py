"""Plot life expectancy against GDP per capita for a given year."""

import matplotlib.pyplot as plt
import pandas as pd

from load_csv import load


def get_values_for_year(
    dataset: pd.DataFrame,
    year: int,
    name: str,
) -> pd.Series | None:
    """Return one value per country for the given year.

    Args:
        dataset: Dataset with a country column and year columns.
        year: Year to extract.
        name: Name given to the returned series.

    Returns:
        A series indexed by country, or None if the year is missing.
    """
    if str(year) not in dataset.columns:
        print(f"Error: year {year} not found in the {name} dataset.")
        return None
    return dataset.set_index("country")[str(year)].rename(name)


def build_yearly_frame(
    income: pd.DataFrame,
    life: pd.DataFrame,
    year: int,
) -> pd.DataFrame | None:
    """Join GDP and life expectancy per country for a given year.

    Args:
        income: GDP per capita dataset.
        life: Life expectancy dataset.
        year: Year to extract.

    Returns:
        A frame with 'gdp' and 'life_expectancy' columns, or None on error.
    """
    gdp = get_values_for_year(income, year, "gdp")
    life_exp = get_values_for_year(life, year, "life_expectancy")
    if gdp is None or life_exp is None:
        return None
    return pd.concat([gdp, life_exp], axis=1).dropna()


def plot_projection(frame: pd.DataFrame, year: int) -> None:
    """Draw a scatter plot of life expectancy against GDP per capita.

    Args:
        frame: Frame with 'gdp' and 'life_expectancy' columns.
        year: Year shown in the title.
    """
    figure, axis = plt.subplots()
    axis.scatter(frame["gdp"], frame["life_expectancy"], label="Countries")
    axis.set_xscale("log")
    axis.set_title(f"Life expectancy vs GDP per capita in {year}")
    axis.set_xlabel("Gross domestic product")
    axis.set_ylabel("Life Expectancy")
    axis.legend()
    figure.tight_layout()


def main() -> None:
    """Load both datasets and plot the projection for the year 1900."""
    year = 1900
    income_path = (
        "income_per_person_gdppercapita_ppp_inflation_adjusted.csv"
    )
    income = load(income_path)
    life = load("life_expectancy_years.csv")
    if income is None or life is None:
        return
    frame = build_yearly_frame(income, life, year)
    if frame is None or frame.empty:
        print(f"Error: no data available for {year}.")
        return
    plot_projection(frame, year)
    plt.show()


if __name__ == "__main__":
    main()
