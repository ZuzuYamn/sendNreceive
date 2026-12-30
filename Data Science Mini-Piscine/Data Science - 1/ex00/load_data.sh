#!/bin/bash
set -euo pipefail
shopt -s nullglob

PSQL=(psql -v ON_ERROR_STOP=1 --quiet --username "$POSTGRES_USER" --dbname "$POSTGRES_DB")
loaded=0

for file in /data/data_202*_*.csv; do
    table=$(basename "$file" .csv)
    echo "Loading $file -> table $table"
    "${PSQL[@]}" <<SQL
DROP TABLE IF EXISTS "$table";
CREATE TABLE "$table" (
    event_time    timestamp,
    event_type    text,
    product_id    bigint,
    category_id   bigint,
    category_code text,
    brand         text,
    price         numeric(10,2),
    user_id       bigint,
    user_session  text
);
\copy "$table" FROM '$file' WITH (FORMAT csv, HEADER true)
SQL
    loaded=$((loaded + 1))
done

if [ "$loaded" -eq 0 ]; then
    echo "WARNING: no /data/data_202*_*.csv file found, the database is empty."
fi
