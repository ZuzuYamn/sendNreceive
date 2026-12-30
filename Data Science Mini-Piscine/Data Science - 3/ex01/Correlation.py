"""Exercise 01: correlation of every feature with the "knight" target.

Usage (run from the folder that holds the CSV file):
    python3 ex01/Correlation.py [Train_knight.csv]
"""
import sys

import pandas as pd

TARGET = "knight"


def main():
    path = sys.argv[1] if len(sys.argv) > 1 else "Train_knight.csv"
    df = pd.read_csv(path)
    corr = df.corr(numeric_only=True)[TARGET]
    print(corr.sort_values(ascending=False).to_string())


if __name__ == "__main__":
    main()