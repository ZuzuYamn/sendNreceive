#!/usr/bin/env python3
"""Variance of each skill (principal component) and cumulative variance.

Usage: ./variances.py Train_knight.csv
"""
import sys
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402
import pandas as pd  # noqa: E402
from sklearn.decomposition import PCA  # noqa: E402

TARGET_PERCENT = 90
OUTPUT_IMAGE = Path(__file__).resolve().parent / "variances.png"


def load_features(path):
    """Return the numeric feature columns, without the knight label."""
    data = pd.read_csv(path).drop(columns=["knight"], errors="ignore")
    return data.select_dtypes(include="number")


def save_plot(cumulative):
    """Plot the cumulative explained variance against the components."""
    components = range(1, len(cumulative) + 1)
    plt.figure()
    plt.plot(components, cumulative)
    plt.xlabel("Number of components")
    plt.ylabel("Explained variance (%)")
    plt.grid(alpha=0.3)
    plt.savefig(OUTPUT_IMAGE, dpi=100, bbox_inches="tight")
    plt.close()
    print(f"\nGraph saved to {OUTPUT_IMAGE}")


def main():
    """Print the variances, the cumulative variances and the plot."""
    if len(sys.argv) != 2:
        sys.exit("Usage: ./variances.py Train_knight.csv")
    features = load_features(sys.argv[1])
    pca = PCA().fit(features)

    variances = pca.explained_variance_ratio_ * 100
    cumulative = np.cumsum(variances)
    needed = int(np.argmax(cumulative >= TARGET_PERCENT)) + 1

    print("Variances (Percentage):")
    print(variances)
    print()
    print("Cumulative Variances (Percentage):")
    print(cumulative)
    print(f"\nComponents needed to reach {TARGET_PERCENT}%: {needed}")
    save_plot(cumulative)


if __name__ == "__main__":
    main()