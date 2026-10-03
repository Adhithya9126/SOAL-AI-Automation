-- Task 4 - Daily Challenge: Salary Review Eligibility
-- Find employees who satisfy both criteria:
-- 1. Experience is greater than 2 years
-- 2. Salary is below 70,000
-- Display Columns: Employee Name, Department, Experience, Salary.

SELECT 
    name AS "Employee Name",
    department,
    experience,
    salary
FROM employees
WHERE experience > 2 
  AND salary < 70000;
  