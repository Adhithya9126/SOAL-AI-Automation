-- Task 1 - Foundation: Bot Efficiency & Running Average
-- Formula: efficiency = (tasks_completed - failed_tasks) * 100.0 / tasks_completed
-- Window Function: Running average of tasks_completed partitioned by bot_id.
-- Display: Bot Name | Execution Date | Tasks Completed | Failed Tasks | Efficiency | Running Avg Completed

SELECT 
    bot_name AS "Bot Name",
    execution_date AS "Execution Date",
    tasks_completed AS "Tasks Completed",
    failed_tasks AS "Failed Tasks",
    ROUND(((tasks_completed - failed_tasks) * 100.0 / tasks_completed), 2) AS "Efficiency",
    ROUND(AVG(tasks_completed) OVER(
        PARTITION BY bot_id 
        ORDER BY execution_date
    ), 2) AS "Running Avg Completed"
FROM Bot_Logs
ORDER BY bot_id, execution_date;