from pathlib import Path

import matplotlib.pyplot as plt

from common.db import count_events_by_type

OUT_DIR = Path(__file__).resolve().parent


def main():
    counts = count_events_by_type()
    print(counts.to_string(index=False))

    fig, ax = plt.subplots(figsize=(7, 7))
    ax.pie(
        counts["n"],
        labels=counts["event_type"],
        autopct="%1.1f%%",
        startangle=90,
        counterclock=False,
    )
    ax.set_title("What people do on the site (Oct 2022 - Feb 2023)")
    ax.axis("equal")
    fig.savefig(OUT_DIR / "pie.png", dpi=120, bbox_inches="tight")
    print(f"Saved {OUT_DIR / 'pie.png'}")


if __name__ == "__main__":
    main()