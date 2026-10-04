-- Task 4 - Daily Challenge: Strongest-Performing Categories
-- Find categories where total sales exceed ₹50,000 using HAVING.
-- Display Columns: Category, Total Sales.

SELECT 
    category AS "Category",
    SUM(amount) AS "Total Sales"
FROM orders
GROUP BY category
HAVING SUM(amount) > 50000
ORDER BY "Total Sales" DESC;