#!/usr/bin/env python3
"""Decision tree classifier for the knight data.

Usage: ./Tree.py Train_knight.csv Test_knight.csv
Writes Tree.txt (one prediction per line) and tree.png (the tree graph)
next to this script.
"""
import sys
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import pandas as pd  # noqa: E402
from sklearn.model_selection import cross_val_score  # noqa: E402
from sklearn.tree import DecisionTreeClassifier, plot_tree  # noqa: E402

LABELS = ["Jedi", "Sith"]
LABEL_MAP = {"Jedi": 0, "Sith": 1}
HERE = Path(__file__).resolve().parent
OUTPUT_TEXT = HERE / "Tree.txt"
OUTPUT_IMAGE = HERE / "tree.png"


def load_train(path):
    """Return the feature table and the encoded knight label."""
    data = pd.read_csv(path)
    target = data["knight"]
    if not pd.api.types.is_numeric_dtype(target):
        target = target.map(LABEL_MAP)
    features = data.drop(columns=["knight"]).select_dtypes(include="number")
    return features, target


def load_test(path, columns):
    """Return the test features in the same column order as training."""
    data = pd.read_csv(path).drop(columns=["knight"], errors="ignore")
    return data[list(columns)]


def write_predictions(path, predictions):
    """Write one Jedi or Sith label per line."""
    with open(path, "w", encoding="utf-8") as file:
        for value in predictions:
            file.write(f"{LABELS[int(value)]}\n")


def save_tree(model, feature_names):
    """Draw the fitted tree and save it as a PNG."""
    figure, axis = plt.subplots(figsize=(30, 15))
    plot_tree(model, feature_names=list(feature_names),
              class_names=LABELS, filled=True, ax=axis, fontsize=8)
    axis.set_title("Decision tree trained on all knight features")
    figure.savefig(OUTPUT_IMAGE, dpi=100, bbox_inches="tight")
    plt.close(figure)
    print(f"Tree graph saved to {OUTPUT_IMAGE}")


def main():
    """Train, check the f1-score, save the graph and write predictions."""
    if len(sys.argv) != 3:
        sys.exit("Usage: ./Tree.py Train_knight.csv Test_knight.csv")
    features, target = load_train(sys.argv[1])
    test = load_test(sys.argv[2], features.columns)

    model = DecisionTreeClassifier(random_state=42)
    scores = cross_val_score(model, features, target, cv=5,
                             scoring="f1_macro")
    print(f"Cross-validated macro f1-score: {scores.mean():.4f}")

    model.fit(features, target)
    save_tree(model, features.columns)
    write_predictions(OUTPUT_TEXT, model.predict(test))
    print(f"Predictions written to {OUTPUT_TEXT}")


if __name__ == "__main__":
    main()