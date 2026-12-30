#!/usr/bin/env python3
"""Heatmap of the correlation coefficients between the knight features.

Usage: ./Heatmap.py Train_knight.csv
"""
import sys
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import pandas as pd  # noqa: E402
import seaborn as sns  # noqa: E402

LABEL_MAP = {"Jedi": 0, "Sith": 1}
OUTPUT_IMAGE = Path(__file__).resolve().parent / "Heatmap.png"


def load_data(path):
    """Read the CSV and encode the knight column as 0 (Jedi) or 1 (Sith)."""
    data = pd.read_csv(path)
    knight = data.get("knight")
    if knight is not None and not pd.api.types.is_numeric_dtype(knight):
        data["knight"] = knight.map(LABEL_MAP)
    return data


def main():
    """Compute the correlation matrix and save its heatmap."""
    if len(sys.argv) != 2:
        sys.exit("Usage: ./Heatmap.py Train_knight.csv")
    data = load_data(sys.argv[1])
    correlation = data.corr(numeric_only=True)

    plt.figure(figsize=(12, 10))
    sns.heatmap(correlation, cmap="rocket")
    plt.title("Correlation between knight features")
    plt.tight_layout()
    plt.savefig(OUTPUT_IMAGE, dpi=100)
    plt.close()
    print(f"Heatmap saved to {OUTPUT_IMAGE}")


if __name__ == "__main__":
    main()