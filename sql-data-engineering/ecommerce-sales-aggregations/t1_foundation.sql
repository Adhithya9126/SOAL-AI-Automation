-- Task 1 - Foundation: Overall Sales Metrics
-- Calculate: Total Sales, Average Order Value, Highest Order Value, Lowest Order Value.

SELECT 
    SUM(amount) AS total_sales,
    ROUND(AVG(amount), 2) AS average_order_value,
    MAX(amount) AS highest_order_value,
    MIN(amount) AS lowest_order_value
FROM orders;
