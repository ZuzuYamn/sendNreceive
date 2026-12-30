#!/bin/bash
set -euo pipefail

SRC="${1:?usage: $0 <customer_dir | file.csv>}"

if [ -d "$SRC" ]; then
    FILES=("$SRC"/*.csv)
else
    FILES=("$SRC")
fi

sql() {
    docker exec -i ds_db sh -c \
        'PGPASSWORD="$POSTGRES_PASSWORD" psql -q -v ON_ERROR_STOP=1 -U "$POSTGRES_USER" -d "$POSTGRES_DB"'
}

column_defs() {
    tr -d '\r' < "$1" | awk -F',' '
    NR == 1 {
        ncol = NF
        for (i = 1; i <= NF; i++) name[i] = $i
        next
    }
    {
        for (i = 1; i <= NF; i++) {
            v = $i
            if (v == "") continue
            seen[i] = 1
            if (v !~ /^[0-9][0-9][0-9][0-9]-[0-9][0-9]-[0-9][0-9][ T][0-9][0-9]:[0-9][0-9]:[0-9][0-9]/)
                bad_ts[i] = 1
            if (v ~ /^-?[0-9]+$/) {
                d = v
                sub(/^-/, "", d)
                if (length(d) > maxlen[i]) maxlen[i] = length(d)
                if (length(d) > 19 || (length(d) == 19 && d > "9223372036854775807"))
                    huge[i] = 1
            } else {
                bad_int[i] = 1
            }
            if (v !~ /^-?[0-9]*\.?[0-9]+$/) bad_num[i] = 1
            if (v !~ /^[0-9a-fA-F-]+$/ || length(v) != 36) bad_uuid[i] = 1
        }
    }
    END {
        for (i = 1; i <= ncol; i++) {
            t = "TEXT"
            if (!seen[i]) t = "TEXT"
            else if (!bad_ts[i]) t = "TIMESTAMP"
            else if (!bad_int[i]) t = huge[i] ? "NUMERIC" : (maxlen[i] <= 9 ? "INTEGER" : "BIGINT")
            else if (!bad_num[i]) t = "NUMERIC"
            else if (!bad_uuid[i]) t = "UUID"
            print "\"" name[i] "\" " t
        }
    }'
}

for f in "${FILES[@]}"; do
    [ -f "$f" ] || continue
    table=$(basename "$f" .csv)
    cols=$(column_defs "$f" | paste -sd, -)
    echo "-> table \"$table\""
    {
        echo "DROP TABLE IF EXISTS \"$table\";"
        echo "CREATE TABLE \"$table\" ($cols);"
        echo "COPY \"$table\" FROM STDIN WITH (FORMAT csv, HEADER true);"
        tr -d '\r' < "$f"
        echo '\.'
    } | sql
done

echo "Done."