-- Task 4 - Daily Challenge: Predictive Maintenance - Failure Trend Detection (CTE + LAG)
-- Using a CTE and LAG(), identify bots whose failed_tasks are INCREASING day-over-day.
-- Display: Bot Name | Execution Date | Failed Tasks | Previous Day Failed Tasks

WITH DailyFailureComparison AS (
    SELECT 
        bot_name,
        execution_date,
        failed_tasks,
        LAG(failed_tasks) OVER(
            PARTITION BY bot_id 
            ORDER BY execution_date
        ) AS previous_day_failed_tasks
    FROM Bot_Logs
)
SELECT 
    bot_name AS "Bot Name",
    execution_date AS "Execution Date",
    failed_tasks AS "Failed Tasks",
    previous_day_failed_tasks AS "Previous Day Failed Tasks"
FROM DailyFailureComparison
WHERE previous_day_failed_tasks IS NOT NULL
  AND failed_tasks > previous_day_failed_tasks
ORDER BY bot_name, execution_date;