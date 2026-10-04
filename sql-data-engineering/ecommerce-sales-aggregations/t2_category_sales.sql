-- Task 2 - Function Challenge: Category-Wise Sales Report
-- Generate a report showing total sales grouped by product category.

SELECT 
    category AS "Category",
    SUM(amount) AS "Total Sales"
FROM orders
GROUP BY category
ORDER BY "Total Sales" DESC;