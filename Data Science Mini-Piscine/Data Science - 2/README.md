# Training Piscine datascience 2 - Data Viz

Everything runs in Docker: one container for PostgreSQL, one for Python.
No local PostgreSQL or VM needed.

## Setup (once)

```bash
docker compose up -d db
```

If your PostgreSQL database is empty, load the monthly CSV files
(October 2022 to February 2023) into the `data/` folder, then run:

```bash
docker compose run --rm app python load_data.py
```

If you already have your module 01 warehouse, point the app at it instead by
changing `DATABASE_URL` and `TABLE_NAME` in `docker-compose.yml`. The table
must contain these columns: `event_time, event_type, user_id, user_session, price`.

## Run the exercises

```bash
docker compose run --rm app python ex00/pie.py
docker compose run --rm app python ex01/chart.py
docker compose run --rm app python ex02/mustache.py
docker compose run --rm app python ex03/Building.py
docker compose run --rm app python ex04/elbow.py
docker compose run --rm app python ex05/Clustering.py
```

Each script prints its numbers and saves its charts in its own `exNN/` folder.

## Choices made

- Date window: 1 October 2022 to 28 February 2023 included. February is included
  in every graph.
- Purchases only for exercises 01 to 05. Exercise 00 counts all event types.
- Nothing is removed from the data. Negative prices are kept. Outliers are only
  hidden in the display (`showfliers=False`).
- Orders = distinct `user_session` with a purchase.
- Customer features for clustering (RFM): recency in days, frequency = orders,
  monetary = total spend. Features are standardized before K-Means.
- Number of clusters: the elbow in `ex04/elbow.png` is the starting point. The
  subject requires at least 4 segments (new, inactive, loyalty tiers), so
  `ex05` uses 5 clusters by default. Change with
  `docker compose run --rm -e N_CLUSTERS=4 app python ex05/Clustering.py`.