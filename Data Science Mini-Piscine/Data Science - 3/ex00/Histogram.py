"""Exercise 00: histograms of the knight features.

Usage (run from the folder that holds the CSV files):
    python3 ex00/Histogram.py [Test_knight.csv] [Train_knight.csv]

Writes:
    Histogram_test.png   one histogram per feature, Test set (green)
    Histogram_train.png  one histogram per feature, Jedi and Sith overlaid
"""
import math
import sys

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

TARGET = "knight"
JEDI, SITH = 0, 1
COLS = 5
BINS = 30


def feature_names(df):
    """Return every column except the target."""
    return [col for col in df.columns if col != TARGET]


def make_grid(n_plots):
    """Create a grid of COLS columns and return the axes actually used."""
    rows = math.ceil(n_plots / COLS)
    fig, axes = plt.subplots(rows, COLS, figsize=(COLS * 3, rows * 2.5))
    axes = np.atleast_1d(axes).ravel()
    for ax in axes[n_plots:]:
        ax.set_visible(False)
    return fig, axes[:n_plots]


def plot_test(df, out_path):
    """Histogram of each feature of the Test set."""
    features = feature_names(df)
    fig, axes = make_grid(len(features))
    for ax, col in zip(axes, features):
        ax.hist(df[col].dropna(), bins=BINS, color="green", alpha=0.6,
                label="Knight")
        ax.set_title(col, fontsize=9)
        ax.tick_params(labelsize=6)
        ax.legend(fontsize=6)
    fig.tight_layout()
    fig.savefig(out_path, dpi=120)
    plt.close(fig)


def plot_train(df, out_path):
    """Histogram of each feature, Jedi and Sith overlaid on shared bins."""
    features = feature_names(df)
    jedi = df[df[TARGET] == JEDI]
    sith = df[df[TARGET] == SITH]
    fig, axes = make_grid(len(features))
    for ax, col in zip(axes, features):
        bins = np.histogram_bin_edges(df[col].dropna(), bins=BINS)
        ax.hist(jedi[col].dropna(), bins=bins, color="blue", alpha=0.5,
                label="Jedi")
        ax.hist(sith[col].dropna(), bins=bins, color="red", alpha=0.5,
                label="Sith")
        ax.set_title(col, fontsize=9)
        ax.tick_params(labelsize=6)
        ax.legend(fontsize=6)
    fig.tight_layout()
    fig.savefig(out_path, dpi=120)
    plt.close(fig)


def main():
    test_path = sys.argv[1] if len(sys.argv) > 1 else "Test_knight.csv"
    train_path = sys.argv[2] if len(sys.argv) > 2 else "Train_knight.csv"
    plot_test(pd.read_csv(test_path), "Histogram_test.png")
    plot_train(pd.read_csv(train_path), "Histogram_train.png")
    print("Saved Histogram_test.png and Histogram_train.png")


if __name__ == "__main__":
    main()