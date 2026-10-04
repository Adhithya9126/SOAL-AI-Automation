-- Task 3 - Data Validation: City-Wise Sales Ranking
-- Generate a report showing total sales by city, arranged from highest sales to lowest.

SELECT 
    city AS "City",
    SUM(amount) AS "Total Sales"
FROM orders
GROUP BY city
ORDER BY "Total Sales" DESC;