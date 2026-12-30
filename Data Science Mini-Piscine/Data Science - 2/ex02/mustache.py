from pathlib import Path

import matplotlib.pyplot as plt
import seaborn as sns

from common.db import CURRENCY, load_events

OUT_DIR = Path(__file__).resolve().parent


def main():
    sns.set_theme()
    df = load_events(["event_time", "user_id", "price"], event_type="purchase")
    prices = df["price"]
    basket = df.groupby("user_id")["price"].mean()

    print(prices.describe().to_string())

    fig, axes = plt.subplots(3, 1, figsize=(10, 14))

    # All prices, outliers shown. No value is removed from the data.
    sns.boxplot(x=prices, ax=axes[0], color="cornflowerblue")
    axes[0].set_title("Price of purchased items (all data)")
    axes[0].set_xlabel("price")

    # Same data, outlier dots hidden to make the box readable.
    sns.boxplot(x=prices, ax=axes[1], color="mediumseagreen", showfliers=False)
    axes[1].set_title("Price of purchased items (outliers hidden)")
    axes[1].set_xlabel("price")

    # Average basket price per user
    sns.boxplot(x=basket, ax=axes[2], color="skyblue")
    axes[2].set_title("Average basket price per user")
    axes[2].set_xlabel(f"average basket in {CURRENCY}")

    fig.tight_layout()
    fig.savefig(OUT_DIR / "mustache_boxplots.png", dpi=120)
    print(f"Saved {OUT_DIR / 'mustache_boxplots.png'}")


if __name__ == "__main__":
    main()