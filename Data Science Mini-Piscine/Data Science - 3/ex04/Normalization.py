"""Exercise 04: min-max normalization of the knight features.

Each feature becomes (x - min) / (max - min), so it lies between 0 and 1.
The "knight" target is left untouched. Each file is normalized with its
own statistics, as the subject asks.

Usage (run from the folder that holds the CSV files):
    python3 ex04/Normalization.py [Train_knight.csv] [Test_knight.csv]

Prints the normalized data and writes normalization.png: the two scatter
plots of exercise 02 drawn on normalized data.
"""
import sys

import matplotlib.pyplot as plt
import pandas as pd

TARGET = "knight"
JEDI, SITH = 0, 1
SEPARATED_PAIR = ("Prescience", "Strength")
MIXED_PAIR = ("Push", "Deflection")


def normalize(df):
    """Return a copy of df with every feature scaled to [0, 1]."""
    out = df.copy()
    features = [col for col in df.columns if col != TARGET]
    low = df[features].min()
    span = (df[features].max() - low).replace(0, 1)
    out[features] = (df[features] - low) / span
    return out


def draw_scatter(ax, df, pair, title):
    """Scatter one feature pair, colored by side if the target exists."""
    x, y = pair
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

    fig, axes = plt.subplots(2, 2, figsize=(11, 9))
    for row, (name, df) in enumerate(raw):
        scaled = normalize(df)
        print(f"--- {name} normalized ---")
        print(scaled.head())
        print()
        draw_scatter(axes[row][0], scaled, SEPARATED_PAIR,
                     f"{name}: separated clusters")
        draw_scatter(axes[row][1], scaled, MIXED_PAIR, f"{name}: mixed")
    fig.tight_layout()
    fig.savefig("normalization.png", dpi=120)
    print("Saved normalization.png")


if __name__ == "__main__":
    main()