DO $$
DECLARE
tbl   record;
    parts text[] := '{}';
BEGIN
FOR tbl IN
SELECT table_name
FROM information_schema.tables
WHERE table_schema = 'public'
  AND table_name LIKE 'data\_202%\_%'
ORDER BY table_name
    LOOP
        parts := parts || format('SELECT * FROM %I', tbl.table_name);
END LOOP;

    IF array_length(parts, 1) IS NULL THEN
        RAISE EXCEPTION 'no data_202*_* table found';
END IF;

EXECUTE 'DROP TABLE IF EXISTS customers';
EXECUTE 'CREATE TABLE customers AS ' || array_to_string(parts, ' UNION ALL ');
END $$;

SELECT count(*) AS customers_rows FROM customers;
