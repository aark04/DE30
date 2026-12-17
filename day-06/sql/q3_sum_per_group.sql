SELECT location, SUM(total_spent) AS total_amount
FROM sales
GROUP BY location;