-- Task 4 - Daily Challenge: Second Highest Accuracy without LIMIT / TOP
-- Find the model with the second highest accuracy using nested subqueries.
-- Display: Model Name | Accuracy

SELECT 
    model_name AS "Model Name",
    accuracy AS "Accuracy"
FROM Model_Registry
WHERE accuracy = (
    SELECT MAX(accuracy)
    FROM Model_Registry
    WHERE accuracy < (
        SELECT MAX(accuracy) 
        FROM Model_Registry
    )
);