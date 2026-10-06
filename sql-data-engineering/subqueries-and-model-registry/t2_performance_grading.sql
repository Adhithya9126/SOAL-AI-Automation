-- Task 2 - Function Challenge: Performance Grading (CASE WHEN)
-- Create a performance report using conditional logic:
-- - accuracy > 90: 'Excellent - Deploy'
-- - accuracy between 80 and 90: 'Good - Needs Tuning'
-- - else: 'Needs Improvement - Retrain'
-- Display: Model Name | Accuracy | Performance_Grade

SELECT 
    model_name AS "Model Name",
    accuracy AS "Accuracy",
    CASE 
        WHEN accuracy > 90.00 THEN 'Excellent - Deploy'
        WHEN accuracy >= 80.00 AND accuracy <= 90.00 THEN 'Good - Needs Tuning'
        ELSE 'Needs Improvement - Retrain'
    END AS "Performance_Grade"
FROM Model_Registry
ORDER BY accuracy DESC;