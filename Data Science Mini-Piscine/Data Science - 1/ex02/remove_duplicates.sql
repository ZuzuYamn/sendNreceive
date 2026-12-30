BEGIN;

CREATE TABLE customers_dedup AS
WITH ranked AS (
    SELECT c.*,
           LAG(event_time) OVER (
               PARTITION BY event_type, product_id, category_id, category_code,
                            brand, price, user_id, user_session
               ORDER BY event_time
           ) AS prev_time
    FROM customers c
)
SELECT event_time, event_type, product_id, category_id, category_code,
       brand, price, user_id, user_session
FROM ranked
WHERE prev_time IS NULL
   OR event_time - prev_time > INTERVAL '1 second';

DROP TABLE customers;
ALTER TABLE customers_dedup RENAME TO customers;

COMMIT;

SELECT count(*) AS customers_rows_after_dedup FROM customers;
