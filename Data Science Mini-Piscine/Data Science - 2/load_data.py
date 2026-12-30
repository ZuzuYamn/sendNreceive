"""Load the monthly CSV files from data/ into the warehouse table.

Only needed if your PostgreSQL database is empty:
    docker compose up -d db
    docker compose run --rm app python load_data.py
"""
import sys
from pathlib import Path

import pandas as pd
from sqlalchemy import text

from common.db import TABLE_NAME, get_engine

DATA_DIR = Path(__file__).resolve().parent / "data"
CHUNK_SIZE = 200_000
INSERT_SIZE = 5_000  # 5000 rows x 9 columns stays under PostgreSQL's parameter limit


def main():
    files = sorted(DATA_DIR.glob("*.csv"))
    if not files:
        sys.exit(f"No CSV file found in {DATA_DIR}")

    engine = get_engine()
    first = True
    for path in files:
        print(f"Loading {path.name} ...")
        for chunk in pd.read_csv(path, chunksize=CHUNK_SIZE, parse_dates=["event_time"]):
            chunk.to_sql(
                TABLE_NAME,
                engine,
                if_exists="replace" if first else "append",
                index=False,
                chunksize=INSERT_SIZE,
                method="multi",
            )
            first = False

    with engine.begin() as conn:
        conn.execute(text(f"CREATE INDEX IF NOT EXISTS idx_{TABLE_NAME}_type ON {TABLE_NAME} (event_type)"))
        conn.execute(text(f"CREATE INDEX IF NOT EXISTS idx_{TABLE_NAME}_time ON {TABLE_NAME} (event_time)"))
        total = conn.execute(text(f"SELECT COUNT(*) FROM {TABLE_NAME}")).scalar()
    print(f"Done. {total} rows in table '{TABLE_NAME}'.")


if __name__ == "__main__":
    main()