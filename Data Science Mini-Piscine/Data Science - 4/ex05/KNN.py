#!/usr/bin/env python3
"""K-nearest neighbours classifier for the knight data.

Usage: ./KNN.py Train_knight.csv Test_knight.csv
The best k is chosen on a validation split of the training data, then the
model is refit on all the training data. Writes KNN.txt (one prediction per
line) and knn_accuracy.png (accuracy against k) next to this script.
"""
import sys
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import pandas as pd  # noqa: E402
from sklearn.metrics import accuracy_score, f1_score  # noqa: E402
from sklearn.model_selection import train_test_split  # noqa: E402
from sklearn.neighbors import KNeighborsClassifier  # noqa: E402

LABELS = ["Jedi", "Sith"]
LABEL_MAP = {"Jedi": 0, "Sith": 1}
K_VALUES = list(range(1, 30))
HERE = Path(__file__).resolve().parent
OUTPUT_TEXT = HERE / "KNN.txt"
OUTPUT_IMAGE = HERE / "knn_accuracy.png"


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


def accuracy_per_k(train_x, valid_x, train_y, valid_y):
    """Return the validation accuracy for every value of k."""
    scores = []
    for k in K_VALUES:
        model = KNeighborsClassifier(n_neighbors=k).fit(train_x, train_y)
        scores.append(accuracy_score(valid_y, model.predict(valid_x)))
    return scores


def save_plot(scores):
    """Plot the validation accuracy against k and save it as a PNG."""
    plt.figure()
    plt.plot(K_VALUES, scores)
    plt.xlabel("k values")
    plt.ylabel("accuracy")
    plt.grid(alpha=0.3)
    plt.savefig(OUTPUT_IMAGE, dpi=100, bbox_inches="tight")
    plt.close()
    print(f"Graph saved to {OUTPUT_IMAGE}")


def main():
    """Pick the best k, report its scores, and write the predictions."""
    if len(sys.argv) != 3:
        sys.exit("Usage: ./KNN.py Train_knight.csv Test_knight.csv")
    features, target = load_train(sys.argv[1])
    test = load_test(sys.argv[2], features.columns)

    train_x, valid_x, train_y, valid_y = train_test_split(
        features, target, test_size=0.2, random_state=42, stratify=target)
    scores = accuracy_per_k(train_x, valid_x, train_y, valid_y)
    best = max(range(len(scores)), key=lambda i: scores[i])
    best_k = K_VALUES[best]

    best_model = KNeighborsClassifier(n_neighbors=best_k)
    best_model.fit(train_x, train_y)
    f1 = f1_score(valid_y, best_model.predict(valid_x), average="macro")
    print(f"Best k: {best_k}")
    print(f"Validation accuracy: {scores[best] * 100:.2f}%")
    print(f"Validation macro f1-score: {f1:.4f}")
    save_plot(scores)

    final_model = KNeighborsClassifier(n_neighbors=best_k)
    final_model.fit(features, target)
    write_predictions(OUTPUT_TEXT, final_model.predict(test))
    print(f"Predictions written to {OUTPUT_TEXT}")


if __name__ == "__main__":
    main()