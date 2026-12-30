"""Exercise 02: scatter plots of two feature pairs, Train and Test.

Usage (run from the folder that holds the CSV files):
    python3 ex02/points.py [Train_knight.csv] [Test_knight.csv]

Writes points.png with one row per file:
    left column  - a pair where Jedi and Sith form separate clusters
    right column - a pair where they are mixed together
The Test file has no "knight" column, so its points are drawn in green.
"""
import sys

import matplotlib.pyplot as plt
import pandas as pd

TARGET = "knight"
JEDI, SITH = 0, 1
SEPARATED_PAIR = ("Prescience", "Strength")
MIXED_PAIR = ("Push", "Deflection")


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
    datasets = [("Train", pd.read_csv(train_path)),
                ("Test", pd.read_csv(test_path))]

    fig, axes = plt.subplots(2, 2, figsize=(11, 9))
    for row, (name, df) in enumerate(datasets):
        draw_scatter(axes[row][0], df, SEPARATED_PAIR,
                     f"{name}: separated clusters")
        draw_scatter(axes[row][1], df, MIXED_PAIR, f"{name}: mixed")
    fig.tight_layout()
    fig.savefig("points.png", dpi=120)
    print("Saved points.png")


if __name__ == "__main__":
    main()