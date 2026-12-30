# Piscine Data Science 4 - The futur

## Build the image (once)

    docker build -t piscine-ds4 .

## Run an exercise

Run from the repository root, where the CSV files live. The current folder
is mounted into the container as /work.

    docker run --rm -v "$PWD:/work" piscine-ds4 python3 ex00/Confusion_Matrix.py predictions.txt truth.txt
    docker run --rm -v "$PWD:/work" piscine-ds4 python3 ex01/Heatmap.py Train_knight.csv
    docker run --rm -v "$PWD:/work" piscine-ds4 python3 ex02/variances.py Train_knight.csv
    docker run --rm -v "$PWD:/work" piscine-ds4 python3 ex03/Feature_Selection.py Train_knight.csv
    docker run --rm -v "$PWD:/work" piscine-ds4 python3 ex04/Tree.py Train_knight.csv Test_knight.csv
    docker run --rm -v "$PWD:/work" piscine-ds4 python3 ex05/KNN.py Train_knight.csv Test_knight.csv
    docker run --rm -v "$PWD:/work" piscine-ds4 python3 ex06/democracy.py Train_knight.csv Test_knight.csv

Graphs and prediction files are written next to each script, inside its
exercise folder (for example ex04/Tree.txt and ex04/tree.png). Open the PNG
files to view the graphs, since the container has no screen.

## Notes

- Each script is a single file, so the turn-in names match the subject:
  Confusion_Matrix.py, Heatmap.py, variances.py, Feature_Selection.py,
  Tree.py, KNN.py and democracy.py.
- Exercise 00 only uses plain Python for the maths. matplotlib is used just
  to draw the image, as the subject allows.
- Dataset files (Train_knight.csv, Test_knight.csv, predictions.txt,
  truth.txt) are not included. Put them in the repository root.