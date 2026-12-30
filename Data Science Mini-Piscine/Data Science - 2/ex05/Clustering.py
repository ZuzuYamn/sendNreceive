import os
from pathlib import Path

import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.cluster import KMeans

from common.db import CURRENCY
from common.features import build_customer_table, scale

OUT_DIR = Path(__file__).resolve().parent
# 5 segments: New, Inactive, Silver, Gold, Platinum. The business needs at least
# 4 groups. Check elbow.png (exercise 04) to confirm the choice.
N_CLUSTERS = int(os.getenv("N_CLUSTERS", "5"))
TIERS = ["Silver", "Gold", "Platinum"]


def name_clusters(profile):
    """Map cluster id -> segment name, using the median profile of each cluster."""
    names = {}
    inactive = profile["recency"].idxmax()
    names[inactive] = "Inactive"

    rest = profile.drop(inactive)
    new = rest["frequency"].idxmin()
    names[new] = "New customers"

    loyal = profile.drop([inactive, new]).sort_values("monetary").index.tolist()
    if len(loyal) <= len(TIERS):
        loyal_names = TIERS[-len(loyal):] if loyal else []
    else:
        loyal_names = [f"Loyal tier {i + 1}" for i in range(len(loyal))]
    for cluster_id, label in zip(loyal, loyal_names):
        names[cluster_id] = label
    return names


def main():
    if N_CLUSTERS < 4:
        raise SystemExit("N_CLUSTERS must be at least 4")

    sns.set_theme()
    customers = build_customer_table()
    X = scale(customers)

    model = KMeans(n_clusters=N_CLUSTERS, n_init=10, random_state=42).fit(X)
    customers["cluster"] = model.labels_

    profile = customers.groupby("cluster").median()
    names = name_clusters(profile)
    customers["segment"] = customers["cluster"].map(names)

    summary = customers.groupby("segment").agg(
        customers=("monetary", "size"),
        median_recency_days=("recency", "median"),
        median_frequency=("frequency", "median"),
        avg_spend=("monetary", "mean"),
    )
    summary = summary.sort_values("customers", ascending=False)
    print(summary.round(2).to_string())

    # Graph 1: number of customers per segment
    fig, ax = plt.subplots(figsize=(9, 5))
    sns.barplot(
        y=summary.index, x=summary["customers"], hue=summary.index,
        palette="pastel", legend=False, ax=ax,
    )
    for i, value in enumerate(summary["customers"]):
        ax.text(value, i, f" {value:,}", va="center")
    ax.set(xlabel="number of customers", ylabel="")
    ax.set_title("Customers per segment")
    fig.savefig(OUT_DIR / "Clustering_counts.png", dpi=120, bbox_inches="tight")
    plt.close(fig)

    # Graph 2: median recency vs median frequency, bubble = segment size
    fig, ax = plt.subplots(figsize=(9, 6))
    for segment, row in summary.iterrows():
        ax.scatter(
            row["median_recency_days"], row["median_frequency"],
            s=row["customers"] / summary["customers"].max() * 3000,
            alpha=0.6, label=segment,
        )
        ax.annotate(
            f"{segment}\navg spend: {row['avg_spend']:.1f} {CURRENCY}",
            (row["median_recency_days"], row["median_frequency"]),
            textcoords="offset points", xytext=(0, 25), ha="center",
        )
    ax.set(xlabel="median recency (days since last purchase)", ylabel="median frequency (orders)")
    ax.set_title("Segment profiles")
    fig.savefig(OUT_DIR / "Clustering_profiles.png", dpi=120, bbox_inches="tight")
    plt.close(fig)

    print(f"Saved charts in {OUT_DIR}")


if __name__ == "__main__":
    main()