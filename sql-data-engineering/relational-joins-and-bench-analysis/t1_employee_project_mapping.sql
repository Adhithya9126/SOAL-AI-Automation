-- Task 1 - Foundation: Employee Project Mapping (INNER JOIN)
-- Display details of employees currently working on 'Ongoing' projects.
-- Display: Employee Name | Department | Project Name | Client Name | Status

SELECT 
    e.name AS "Employee Name",
    e.department AS "Department",
    p.project_name AS "Project Name",
    p.client_name AS "Client Name",
    p.status AS "Status"
FROM employees e
INNER JOIN projects p ON e.emp_id = p.emp_id
WHERE p.status = 'Ongoing';