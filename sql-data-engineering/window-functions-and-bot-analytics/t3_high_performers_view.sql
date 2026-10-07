-- Task 3 - Data Validation: Dashboard View Creation (VIEW)
-- Create a VIEW named High_Performers that stores bot logs where efficiency > 95%.
-- Then query all records from the view.

CREATE OR REPLACE VIEW High_Performers AS
SELECT 
    log_id,
    bot_id,
    bot_name,
    department,
    tasks_completed,
    failed_tasks,
    ROUND(((tasks_completed - failed_tasks) * 100.0 / tasks_completed), 2) AS efficiency,
    execution_date,
    location
FROM Bot_Logs
WHERE ((tasks_completed - failed_tasks) * 100.0 / tasks_completed) > 95.0;

-- Query the VIEW
SELECT * FROM High_Performers;