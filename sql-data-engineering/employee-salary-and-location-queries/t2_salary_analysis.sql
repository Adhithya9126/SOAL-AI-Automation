-- Task 2 - Function Challenge: Salary Analysis
-- Display employees whose salary is greater than 60,000.
-- Display Columns: Name, Department, Salary.

SELECT 
    name,
    department,
    salary
FROM employees
WHERE salary > 60000
ORDER BY salary DESC;