CREATE OR REPLACE TABLE {table} AS
WITH ranked AS (
    SELECT
        *,
        ROW_NUMBER() OVER (
            PARTITION BY {key}
            ORDER BY {order_col} DESC
        ) AS rn
    FROM {table}
)
SELECT * EXCLUDE (rn)
FROM ranked
WHERE rn = 1;