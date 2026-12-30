#!/usr/bin/env python3
"""Confusion matrix, classification report and heatmap, computed by hand.

Usage: ./Confusion_Matrix.py predictions.txt truth.txt
Rows of the matrix are the true labels, columns are the predicted labels.
"""
import sys
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

LABELS = ["Jedi", "Sith"]
OUTPUT_IMAGE = Path(__file__).resolve().parent / "Confusion_Matrix.png"


def read_labels(path):
    """Return the non-empty, stripped lines of a file."""
    with open(path, encoding="utf-8") as file:
        return [line.strip() for line in file if line.strip()]


def build_matrix(truth, predictions):
    """Count every (truth, prediction) pair in a 2x2 matrix."""
    index = {label: i for i, label in enumerate(LABELS)}
    matrix = [[0, 0], [0, 0]]
    for true_label, predicted in zip(truth, predictions):
        matrix[index[true_label]][index[predicted]] += 1
    return matrix


def class_scores(matrix, label):
    """Return precision, recall, f1-score and support for one class."""
    i = LABELS.index(label)
    true_positive = matrix[i][i]
    predicted_total = sum(row[i] for row in matrix)
    support = sum(matrix[i])
    precision = true_positive / predicted_total if predicted_total else 0.0
    recall = true_positive / support if support else 0.0
    if precision + recall:
        f1 = 2 * precision * recall / (precision + recall)
    else:
        f1 = 0.0
    return precision, recall, f1, support


def print_report(matrix):
    """Print the per-class report, the accuracy and the raw matrix."""
    print(f"{'':10}{'precision':>10}{'recall':>10}"
          f"{'f1-score':>10}{'total':>10}")
    for label in LABELS:
        precision, recall, f1, support = class_scores(matrix, label)
        print(f"{label:10}{precision:>10.2f}{recall:>10.2f}"
              f"{f1:>10.2f}{support:>10}")

    total = sum(sum(row) for row in matrix)
    correct = matrix[0][0] + matrix[1][1]
    accuracy = correct / total if total else 0.0
    print()
    print(f"{'accuracy':10}{'':>30}{accuracy:>10.2f}{total:>10}")
    print()
    print(f"[[{matrix[0][0]} {matrix[0][1]}]")
    print(f" [{matrix[1][0]} {matrix[1][1]}]]")


def save_heatmap(matrix):
    """Draw the confusion matrix as a heatmap and save it as a PNG."""
    figure, axis = plt.subplots(figsize=(6, 5))
    image = axis.imshow(matrix, cmap="viridis")
    figure.colorbar(image, ax=axis)
    for row in range(2):
        for col in range(2):
            axis.text(col, row, str(matrix[row][col]), ha="center",
                      va="center", fontsize=20, color="white")
    axis.set_xticks([0, 1])
    axis.set_yticks([0, 1])
    axis.set_xticklabels(LABELS)
    axis.set_yticklabels(LABELS)
    axis.set_xlabel("Predicted")
    axis.set_ylabel("Truth")
    axis.set_title("Confusion matrix")
    figure.savefig(OUTPUT_IMAGE, dpi=100, bbox_inches="tight")
    plt.close(figure)
    print(f"\nHeatmap saved to {OUTPUT_IMAGE}")


def main():
    """Read both files, then print the report and save the heatmap."""
    if len(sys.argv) != 3:
        sys.exit("Usage: ./Confusion_Matrix.py predictions.txt truth.txt")
    predictions = read_labels(sys.argv[1])
    truth = read_labels(sys.argv[2])
    if len(predictions) != len(truth):
        sys.exit("Error: predictions and truth must have the same length")
    try:
        matrix = build_matrix(truth, predictions)
    except KeyError as error:
        sys.exit(f"Error: unknown label {error}")
    print_report(matrix)
    save_heatmap(matrix)


if __name__ == "__main__":
    main()