-- Question 06: What is the average total_spent per discount_applied segment, and how are NULLs treated?

SELECT
    discount_applied AS segment,
    COUNT(*) AS total_rows,
    COUNT(discount_applied) AS non_null_segment_rows,
    ROUND(AVG(total_spent), 2) AS avg_amount
FROM fact_sales
GROUP BY discount_applied
ORDER BY segment;
