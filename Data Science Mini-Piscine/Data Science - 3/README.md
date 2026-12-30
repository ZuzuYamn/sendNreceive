# Piscine Data Science – Day 3 (The present)

Python 3 project, run entirely inside Docker.

## Setup

Put `Train_knight.csv` and `Test_knight.csv` in the project root (next to this README).

    docker build -t ds3 .

## Run each exercise

Start a shell in the container with the project mounted:

    docker run --rm -it -v "$PWD":/work ds3

Then inside the container:

    python3 ex00/Histogram.py          # -> Histogram_test.png, Histogram_train.png
    python3 ex01/Correlation.py        # prints correlation with "knight"
    python3 ex02/points.py             # -> points.png
    python3 ex03/standardization.py    # prints standardized data, -> standardization.png
    python3 ex04/Normalization.py      # prints normalized data, -> normalization.png
    python3 ex05/split.py Train_knight.csv      # -> Training_knight.csv, Validation_knight.csv
    python3 ex05/split.py Train_knight.csv 42   # same, reproducible with a seed

Or one-shot, without an interactive shell:

    docker run --rm -v "$PWD":/work ds3 python3 ex01/Correlation.py

## Layout

    ex00/Histogram.py        ex03/standardization.py
    ex01/Correlation.py      ex04/Normalization.py
    ex02/points.py           ex05/split.py