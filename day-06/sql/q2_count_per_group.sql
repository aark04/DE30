SELECT location, COUNT(*) AS row_count
FROM sales
GROUP BY location;