-- Task 2 - Function Challenge: Ranking Bots within Departments
-- Rank bots within each department based on total tasks completed using RANK().
-- Display: Department | Bot Name | Total Tasks Completed | Rank

SELECT 
    department AS "Department",
    bot_name AS "Bot Name",
    SUM(tasks_completed) AS "Total Tasks Completed",
    RANK() OVER(
        PARTITION BY department 
        ORDER BY SUM(tasks_completed) DESC
    ) AS "Rank"
FROM Bot_Logs
GROUP BY department, bot_name
ORDER BY department, "Rank";