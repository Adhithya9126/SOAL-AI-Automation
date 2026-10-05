-- Task 4 - Daily Challenge: Unutilized Departments (NOT EXISTS / Subquery)
-- Find departments that have ZERO ongoing projects.
-- Display: Department

SELECT DISTINCT e.department AS "Department"
FROM employees e
WHERE NOT EXISTS (
    SELECT 1 
    FROM projects p 
    WHERE p.department = e.department 
      AND p.status = 'Ongoing'
);