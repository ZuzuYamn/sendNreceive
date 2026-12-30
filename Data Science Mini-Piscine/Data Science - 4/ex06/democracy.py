#!/usr/bin/env python3
"""Voting classifier (hard voting) for the knight data.

Usage: ./democracy.py Train_knight.csv Test_knight.csv
Members: decision tree, logistic regression and KNN. Writes Voting.txt
(one prediction per line) next to this script.
"""
import sys
from pathlib import Path

import pandas as pd
from sklearn.ensemble import VotingClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import cross_val_score
from sklearn.neighbors import KNeighborsClassifier
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.tree import DecisionTreeClassifier

LABELS = ["Jedi", "Sith"]
LABEL_MAP = {"Jedi": 0, "Sith": 1}
OUTPUT_TEXT = Path(__file__).resolve().parent / "Voting.txt"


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


def build_model():
    """Create the hard-voting ensemble of three different models."""
    return VotingClassifier(
        estimators=[
            ("tree", DecisionTreeClassifier(random_state=42)),
            ("logreg", make_pipeline(StandardScaler(),
                                     LogisticRegression(max_iter=1000))),
            ("knn", KNeighborsClassifier(n_neighbors=5)),
        ],
        voting="hard",
    )


def write_predictions(path, predictions):
    """Write one Jedi or Sith label per line."""
    with open(path, "w", encoding="utf-8") as file:
        for value in predictions:
            file.write(f"{LABELS[int(value)]}\n")


def main():
    """Check the cross-validated f1-score, then write the predictions."""
    if len(sys.argv) != 3:
        sys.exit("Usage: ./democracy.py Train_knight.csv Test_knight.csv")
    features, target = load_train(sys.argv[1])
    test = load_test(sys.argv[2], features.columns)

    model = build_model()
    scores = cross_val_score(model, features, target, cv=5,
                             scoring="f1_macro")
    print(f"Cross-validated macro f1-score: {scores.mean():.4f}")

    model.fit(features, target)
    write_predictions(OUTPUT_TEXT, model.predict(test))
    print(f"Predictions written to {OUTPUT_TEXT}")


if __name__ == "__main__":
    main()