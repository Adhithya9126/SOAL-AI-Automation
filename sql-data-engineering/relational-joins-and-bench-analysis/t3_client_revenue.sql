-- Task 3 - Data Validation: Client Revenue Analysis (JOIN + GROUP BY)
-- Finance team wants client-wise total business.
-- Display: Client Name | Number of Projects | Total Budget
-- Exclude rows where client_name is NULL, sorted by Total Budget descending.

SELECT 
    client_name AS "Client Name",
    COUNT(project_id) AS "Number of Projects",
    SUM(budget) AS "Total Budget"
FROM projects
WHERE client_name IS NOT NULL
GROUP BY client_name
ORDER BY "Total Budget" DESC;