#!/usr/bin/env python3
"""Remove multicollinear features using the Variance Inflation Factor.

Usage: ./Feature_Selection.py Train_knight.csv

VIF of a feature i is 1 / (1 - R2_i), where R2_i comes from regressing
feature i on all the other features. The same values are the diagonal of
the inverse of the correlation matrix, which is what is computed here.
"""
import sys

import numpy as np
import pandas as pd

VIF_THRESHOLD = 5.0


def load_features(path):
    """Return the numeric feature columns, without the knight label."""
    data = pd.read_csv(path).drop(columns=["knight"], errors="ignore")
    return data.select_dtypes(include="number")


def compute_vif(features):
    """Return the VIF of every column of the feature table."""
    correlation = np.corrcoef(features.values, rowvar=False)
    vif = np.diag(np.linalg.inv(correlation))
    return pd.Series(vif, index=features.columns)


def print_vif(vif):
    """Print the VIF and the tolerance (1 / VIF) of each feature."""
    table = pd.DataFrame({"VIF": vif, "Tolerance": 1 / vif})
    print(table.to_string(float_format=lambda x: f"{x:.6f}"))


def select_features(features):
    """Drop the feature with the highest VIF until all VIFs are under 5."""
    kept = list(features.columns)
    while True:
        vif = compute_vif(features[kept])
        worst = vif.idxmax()
        if vif[worst] < VIF_THRESHOLD:
            return kept, vif
        kept.remove(worst)


def main():
    """Display the VIF table, then the features that remain."""
    if len(sys.argv) != 2:
        sys.exit("Usage: ./Feature_Selection.py Train_knight.csv")
    features = load_features(sys.argv[1])

    print("VIF of all features:")
    print_vif(compute_vif(features))

    kept, vif = select_features(features)
    print(f"\nVIF after selection (all under {VIF_THRESHOLD:g}):")
    print_vif(vif)
    print(f"\nFeatures kept ({len(kept)}):")
    for name in kept:
        print(name)


if __name__ == "__main__":
    main()