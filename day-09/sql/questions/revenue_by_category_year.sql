SELECT
    d.year,
    p.category,
    COUNT(*) AS line_items,
    SUM(f.quantity) AS total_units,
    ROUND(SUM(f.total_spent), 2) AS total_revenue
FROM fact_sales f
LEFT JOIN dim_date d
    ON f.date_key = d.date_key
LEFT JOIN dim_product p
    ON f.product_key = p.product_key
GROUP BY 1, 2
ORDER BY 1 DESC, 5 DESC;