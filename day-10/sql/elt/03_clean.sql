CREATE OR REPLACE TABLE clean_sales AS
SELECT *
FROM stg_sales
QUALIFY ROW_NUMBER() OVER (
    PARTITION BY transaction_id
    ORDER BY transaction_date DESC NULLS LAST
) = 1;
