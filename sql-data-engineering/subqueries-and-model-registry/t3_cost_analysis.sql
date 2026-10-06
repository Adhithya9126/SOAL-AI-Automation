-- Task 3 - Data Validation: Cost Analysis (Subquery with ANY)
-- Find models whose cost is greater than the cost of ANY model from the HR department.
-- Display: Model Name | Cost | Department

SELECT 
    model_name AS "Model Name",
    cost AS "Cost",
    department AS "Department"
FROM Model_Registry
WHERE cost > ANY (
    SELECT cost 
    FROM Model_Registry 
    WHERE department = 'HR'
)
ORDER BY cost DESC;