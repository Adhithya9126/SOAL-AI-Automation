-- Task 1 - Foundation: Employee Search
-- Display all details of employees who work in the 'AI' department.

SELECT 
    employee_id,
    name,
    department,
    salary,
    experience,
    location
FROM employees
WHERE department = 'AI';