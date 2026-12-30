from pathlib import Path

import matplotlib.pyplot as plt
import seaborn as sns

from common.db import CURRENCY, load_events

OUT_DIR = Path(__file__).resolve().parent


def main():
    sns.set_theme()
    df = load_events(["event_time", "user_id", "price"], event_type="purchase")
    df["day"] = df["event_time"].dt.floor("D")
    df["month"] = df["event_time"].dt.to_period("M")

    daily = df.groupby("day").agg(
        customers=("user_id", "nunique"),
        sales=("price", "sum"),
    )
    daily["avg_spend"] = daily["sales"] / daily["customers"]
    monthly = df.groupby("month")["price"].sum() / 1e6

    # Chart 1: number of customers per day
    fig, ax = plt.subplots(figsize=(10, 5))
    ax.plot(daily.index, daily["customers"], linewidth=1)
    ax.set_ylabel("Number of customers")
    ax.set_title("Customers who bought something, per day")
    fig.savefig(OUT_DIR / "chart_1_customers.png", dpi=120, bbox_inches="tight")
    plt.close(fig)

    # Chart 2: total sales per month, in million Altairian Dollars
    fig, ax = plt.subplots(figsize=(7, 5))
    ax.bar(monthly.index.strftime("%b"), monthly.values, color="lightsteelblue")
    ax.set_xlabel("month")
    ax.set_ylabel(f"total sales in million of {CURRENCY}")
    fig.savefig(OUT_DIR / "chart_2_monthly_sales.png", dpi=120, bbox_inches="tight")
    plt.close(fig)

    # Chart 3: average spend per customer per day
    fig, ax = plt.subplots(figsize=(10, 5))
    ax.fill_between(daily.index, daily["avg_spend"], color="lightsteelblue")
    ax.set_ylabel(f"average spend/customers in {CURRENCY}")
    ax.set_ylim(bottom=0)
    fig.savefig(OUT_DIR / "chart_3_avg_spend.png", dpi=120, bbox_inches="tight")
    plt.close(fig)

    print(f"Charts saved in {OUT_DIR}")


if __name__ == "__main__":
    main()