"""Customer-level features (RFM) used by exercises 04 and 05."""
import numpy as np
import pandas as pd
from sklearn.preprocessing import StandardScaler

from common.db import load_events


def build_customer_table():
    """One row per customer, built from purchases only.

    recency   : days between the customer's last purchase and the day after
                the last purchase in the data
    frequency : number of orders (distinct sessions with a purchase)
    monetary  : total amount spent, in Altairian Dollars
    """
    df = load_events(["event_time", "user_id", "user_session", "price"], event_type="purchase")
    df["day"] = df["event_time"].dt.floor("D")
    reference_day = df["day"].max() + pd.Timedelta(days=1)

    customers = df.groupby("user_id").agg(
        last_purchase=("day", "max"),
        frequency=("user_session", "nunique"),
        monetary=("price", "sum"),
    )
    customers["recency"] = (reference_day - customers["last_purchase"]).dt.days
    return customers[["recency", "frequency", "monetary"]]


def scale(customers):
    return StandardScaler().fit_transform(customers.values)


def elbow_k(ks, inertias):
    """Pick the elbow: the point furthest from the straight line joining the first and last points."""
    x = np.array(ks, dtype=float)
    y = np.array(inertias, dtype=float)
    x_norm = (x - x[0]) / (x[-1] - x[0])
    y_norm = (y - y[-1]) / (y[0] - y[-1])
    distance = np.abs(x_norm + y_norm - 1)
    return int(x[np.argmax(distance)])