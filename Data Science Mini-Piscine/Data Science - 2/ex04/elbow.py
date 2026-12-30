from pathlib import Path

import matplotlib.pyplot as plt
from sklearn.cluster import KMeans

from common.features import build_customer_table, elbow_k, scale

OUT_DIR = Path(__file__).resolve().parent
KS = list(range(1, 11))


def main():
    customers = build_customer_table()
    X = scale(customers)  # scaling so that no feature dominates the distance

    inertias = []
    for k in KS:
        model = KMeans(n_clusters=k, n_init=10, random_state=42).fit(X)
        inertias.append(model.inertia_)
        print(f"k={k:2d}  inertia={model.inertia_:,.0f}")

    fig, ax = plt.subplots(figsize=(7, 6))
    ax.plot(KS, inertias, marker="o")
    ax.set_title("The Elbow Method")
    ax.set_xlabel("Number of clusters")
    ax.set_ylabel("Inertia (within-cluster sum of squares)")
    ax.set_xticks(KS)
    fig.savefig(OUT_DIR / "elbow.png", dpi=120, bbox_inches="tight")

    print(f"Elbow suggests k = {elbow_k(KS, inertias)}")
    print(f"Saved {OUT_DIR / 'elbow.png'}")


if __name__ == "__main__":
    main()