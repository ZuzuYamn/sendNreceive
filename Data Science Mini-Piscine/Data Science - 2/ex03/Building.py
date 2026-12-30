from pathlib import Path

import matplotlib.pyplot as plt
import seaborn as sns

from common.db import CURRENCY, load_events

OUT_DIR = Path(__file__).resolve().parent


def main():
    sns.set_theme()
    df = load_events(["user_id", "user_session", "price"], event_type="purchase")

    # frequency = number of orders (distinct sessions with a purchase)
    # monetary  = total amount spent
    per_user = df.groupby("user_id").agg(
        frequency=("user_session", "nunique"),
        monetary=("price", "sum"),
    )
    print(per_user.describe().to_string())

    fig, axes = plt.subplots(1, 2, figsize=(12, 5))

    sns.histplot(per_user["frequency"], bins=5, ax=axes[0], color="lightsteelblue")
    axes[0].set(xlabel="frequency", ylabel="customers")

    sns.histplot(per_user["monetary"], bins=5, ax=axes[1], color="lightsteelblue")
    axes[1].set(xlabel=f"monetary value in {CURRENCY}", ylabel="customers")

    fig.tight_layout()
    fig.savefig(OUT_DIR / "Building.png", dpi=120)
    print(f"Saved {OUT_DIR / 'Building.png'}")


if __name__ == "__main__":
    main()