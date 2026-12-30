BEGIN;

CREATE TABLE items AS
SELECT product_id,
       MAX(category_id)   AS category_id,
       MAX(category_code) AS category_code,
       MAX(brand)         AS brand
FROM customers
GROUP BY product_id;

DO $$
DECLARE
conflicts bigint;
BEGIN
SELECT count(*) INTO conflicts
FROM (
         SELECT product_id
         FROM customers
         GROUP BY product_id
         HAVING count(DISTINCT category_id)   > 1
             OR count(DISTINCT category_code) > 1
             OR count(DISTINCT brand)         > 1
     ) AS c;

IF conflicts > 0 THEN
        RAISE EXCEPTION '% product(s) have conflicting attributes, aborting', conflicts;
END IF;
END $$;

ALTER TABLE items ADD PRIMARY KEY (product_id);

ALTER TABLE customers
DROP COLUMN category_id,
    DROP COLUMN category_code,
    DROP COLUMN brand;

COMMIT;

SELECT
    (SELECT count(*) FROM customers)                                   AS events,
    (SELECT count(*) FROM customers c LEFT JOIN items i USING (product_id)) AS events_after_join,
    (SELECT count(*) FROM items)                                       AS products;