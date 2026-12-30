"""Shared database access for every exercise.

The date window, the table name and the connection are defined here only,
so every exercise reads exactly the same data.
"""
import os

import pandas as pd
from sqlalchemy import create_engine, text

DATABASE_URL = os.getenv(
    "DATABASE_URL",
    "postgresql+psycopg2://piscine:piscine@db:5432/piscine",
)
TABLE_NAME = os.getenv("TABLE_NAME", "customers")

START_DATE = "2022-10-01"
END_DATE = "2023-03-01"  # exclusive, so all of February 2023 is included
CURRENCY = "Ⱥ"  # Altairian Dollar

_engine = None


def get_engine():
    global _engine
    if _engine is None:
        _engine = create_engine(DATABASE_URL)
    return _engine


def _window():
    return {"start": START_DATE, "end": END_DATE}


def count_events_by_type():
    """Number of events of each event_type in the date window (exercise 00)."""
    query = text(
        f"""
        SELECT event_type, COUNT(*) AS n
        FROM {TABLE_NAME}
        WHERE event_time >= :start AND event_time < :end
        GROUP BY event_type
        ORDER BY n DESC
        """
    )
    return pd.read_sql(query, get_engine(), params=_window())


def load_events(columns, event_type=None):
    """Return the requested columns for the date window as a DataFrame.

    If event_type is given, only rows of that type are kept.
    event_time is returned as a timezone-naive UTC timestamp.
    """
    params = _window()
    where = "event_time >= :start AND event_time < :end"
    if event_type is not None:
        where += " AND event_type = :event_type"
        params["event_type"] = event_type
    query = text(f"SELECT {', '.join(columns)} FROM {TABLE_NAME} WHERE {where}")
    df = pd.read_sql(query, get_engine(), params=params)
    if "event_time" in df.columns:
        df["event_time"] = pd.to_datetime(df["event_time"], utc=True).dt.tz_localize(None)
    return df