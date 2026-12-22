CREATE OR REPLACE TABLE raw_sales AS
SELECT * FROM read_csv(getvariable('raw_csv'), all_varchar = true);
