"""Exercise 05: random split of Train_knight.csv into training and validation.

Usage:
    python3 ex05/split.py Train_knight.csv [seed]

The rows are shuffled, then the first 80 % go to Training_knight.csv and the
remaining 20 % go to Validation_knight.csv, both written next to the input.
An optional integer seed makes the split reproducible.

Why 80 / 20:
- Training gets most of the rows so the model has enough examples to learn
  from.
- Validation keeps 20 % of the rows unseen during training, so we can measure
  how well the model generalizes and tune it without touching the test data.
- Test_knight.csv is never used for tuning; it stays as the final check.
"""
import os
import sys

import pandas as pd

TRAIN_RATIO = 0.8


def main():
    if len(sys.argv) not in (2, 3):
        print("Usage: python3 ex05/split.py Train_knight.csv [seed]",
              file=sys.stderr)
        sys.exit(1)
    src = sys.argv[1]
    seed = int(sys.argv[2]) if len(sys.argv) == 3 else None

    df = pd.read_csv(src)
    shuffled = df.sample(frac=1, random_state=seed).reset_index(drop=True)
    cut = round(len(shuffled) * TRAIN_RATIO)
    training = shuffled.iloc[:cut]
    validation = shuffled.iloc[cut:]

    out_dir = os.path.dirname(os.path.abspath(src))
    training.to_csv(os.path.join(out_dir, "Training_knight.csv"), index=False)
    validation.to_csv(os.path.join(out_dir, "Validation_knight.csv"),
                      index=False)

    total = len(df)
    print(f"Training_knight.csv:   {len(training)} rows "
          f"({len(training) / total:.0%})")
    print(f"Validation_knight.csv: {len(validation)} rows "
          f"({len(validation) / total:.0%})")


if __name__ == "__main__":
    main()