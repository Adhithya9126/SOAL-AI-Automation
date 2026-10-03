-- Task 3 - Data Validation: Location-Based Headcount Analysis
-- Generate a report showing employee count per location.
-- Display Columns: Location, Employee Count.

SELECT 
    location AS "Location",
    COUNT(employee_id) AS "Employee Count"
FROM employees
GROUP BY location
ORDER BY "Employee Count" DESC;