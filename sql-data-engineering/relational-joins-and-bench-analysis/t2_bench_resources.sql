-- Task 2 - Function Challenge: Bench Resource Identification (LEFT JOIN)
-- Identify employees NOT assigned to any project (bench resources), 
-- while listing all employees with their assigned project (or NULL if unassigned).
-- Display: Employee Name | Project Name

SELECT 
    e.name AS "Employee Name",
    p.project_name AS "Project Name"
FROM employees e
LEFT JOIN projects p ON e.emp_id = p.emp_id;