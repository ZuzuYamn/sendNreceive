"""Exercise 03: z-score standardization of the knight features.

Each feature becomes (x - mean) / std, so it has mean 0 and std 1.
The "knight" target is left untouched. Each file is standardized with its
own statistics, as the subject asks.

Usage (run from the folder that holds the CSV files):
    python3 ex03/standardization.py [Train_knight.csv] [Test_knight.csv]

Prints the standardized data and writes standardization.png, the separated
scatter plot from exercise 02 drawn on standardized data.
"""
import sys

import matplotlib.pyplot as plt
import pandas as pd

TARGET = "knight"
JEDI, SITH = 0, 1
PAIR = ("Prescience", "Strength")


def standardize(df):
    """Return a copy of df with every feature z-scored."""
    out = df.copy()
    features = [col for col in df.columns if col != TARGET]
    mean = df[features].mean()
    std = df[features].std(ddof=0).replace(0, 1)
    out[features] = (df[features] - mean) / std
    return out


def draw_scatter(ax, df, title):
    """Scatter PAIR, colored by side if the target exists."""
    x, y = PAIR
    if TARGET in df.columns:
        for value, color, name in ((SITH, "red", "Sith"),
                                   (JEDI, "blue", "Jedi")):
            subset = df[df[TARGET] == value]
            ax.scatter(subset[x], subset[y], c=color, alpha=0.3, s=12,
                       label=name)
    else:
        ax.scatter(df[x], df[y], c="green", alpha=0.3, s=12, label="Knight")
    ax.set_xlabel(x)
    ax.set_ylabel(y)
    ax.set_title(title)
    ax.legend(fontsize=8)


def main():
    train_path = sys.argv[1] if len(sys.argv) > 1 else "Train_knight.csv"
    test_path = sys.argv[2] if len(sys.argv) > 2 else "Test_knight.csv"
    raw = [("Train", pd.read_csv(train_path)),
           ("Test", pd.read_csv(test_path))]

    fig, axes = plt.subplots(1, 2, figsize=(11, 4.5))
    for ax, (name, df) in zip(axes, raw):
        scaled = standardize(df)
        print(f"--- {name} standardized ---")
        print(scaled.head())
        print()
        draw_scatter(ax, scaled, f"{name}: standardized")
    fig.tight_layout()
    fig.savefig("standardization.png", dpi=120)
    print("Saved standardization.png")


if __name__ == "__main__":
    main()