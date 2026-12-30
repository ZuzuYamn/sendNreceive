  #!/bin/sh
  set -e

  PG_BIN=/usr/lib/postgresql/15/bin
  export PGPASSWORD="$POSTGRES_PASSWORD"

  if [ ! -s "$PGDATA/PG_VERSION" ]; then
      printf '%s\n' "$POSTGRES_PASSWORD" > /tmp/pwfile
      "$PG_BIN/initdb" -D "$PGDATA" -U "$POSTGRES_USER" \
          --pwfile=/tmp/pwfile --auth=scram-sha-256 > /dev/null
      rm -f /tmp/pwfile
      echo "host all all all scram-sha-256" >> "$PGDATA/pg_hba.conf"

      "$PG_BIN/pg_ctl" -D "$PGDATA" -w start > /dev/null
      psql -v ON_ERROR_STOP=1 -U "$POSTGRES_USER" -d postgres \
          -c "CREATE DATABASE \"$POSTGRES_DB\";"
      "$PG_BIN/pg_ctl" -D "$PGDATA" -m fast -w stop > /dev/null
  fi

  exec "$PG_BIN/postgres" -D "$PGDATA" -c listen_addresses='*'