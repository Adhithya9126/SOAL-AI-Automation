-- Task 1 - Foundation: Above Average Models (Scalar Subquery)
-- Find models whose accuracy is greater than the average accuracy of all models.
-- Display: Model Name | Accuracy | Department

SELECT 
    model_name AS "Model Name",
    accuracy AS "Accuracy",
    department AS "Department"
FROM Model_Registry
WHERE accuracy > (
    SELECT AVG(accuracy) 
    FROM Model_Registry
)
ORDER BY accuracy DESC;