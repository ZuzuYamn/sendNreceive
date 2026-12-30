# ex00 - Show me your DB

PostgreSQL + pgAdmin, both in Docker. Nothing to install on the host except Docker.

## 1. Get the data

Put the monthly CSV files in `ex00/data/` and name them so they match `data_202*_*.csv`, for example:

    ex00/data/data_2022_oct.csv
    ex00/data/data_2022_nov.csv

(The original files are named like `2022-Oct.csv`, so rename them.)

## 2. Start everything

    cd ex00
    docker compose up -d
    docker compose logs -f db      # wait for "database system is ready to accept connections"

The first start creates one table per CSV (`load_data.sh`). This can take a long time for the big files. Be patient.

## 3. Open the DB in pgAdmin

1. Go to http://localhost:5050 and log in with `admin@42.fr` / `admin`.
2. Right-click **Servers → Register → Server**.
3. Tab **General**: name `piscine`.
4. Tab **Connection**: host `db`, port `5432`, username `piscine`, password `piscine`.
5. Browse to **piscine → Schemas → public → Tables**, right-click a table, **View/Edit Data → All Rows**.
6. To search for an ID, use the **Filter** (funnel icon) or the **Filter** box above the grid, e.g. `user_id = 100`.

## Running the other exercises

From the repo root:

    sql() { docker compose -f ex00/docker-compose.yml exec -T db psql -U piscine -d piscine -v ON_ERROR_STOP=1 "$@"; }
    sql < ex01/customers_table.sql
    sql < ex02/remove_duplicates.sql
    sql < ex03/fusion.sql

## Reset

    cd ex00 && docker compose down -v   # deletes the DB volume; the next `up` reloads the CSVs