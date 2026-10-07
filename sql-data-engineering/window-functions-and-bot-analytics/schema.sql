-- Schema and Dataset Setup: Bot_Logs Table
CREATE TABLE IF NOT EXISTS Bot_Logs (
    log_id INT PRIMARY KEY,
    bot_id INT NOT NULL,
    bot_name VARCHAR(50) NOT NULL,
    department VARCHAR(50) NOT NULL,
    tasks_completed INT NOT NULL,
    failed_tasks INT NOT NULL,
    execution_date DATE NOT NULL,
    location VARCHAR(50) NOT NULL
);

INSERT INTO Bot_Logs (log_id, bot_id, bot_name, department, tasks_completed, failed_tasks, execution_date, location) VALUES
(1, 101, 'InvoiceBot', 'Finance', 120, 2, '2026-09-01', 'Chennai'),
(2, 101, 'InvoiceBot', 'Finance', 130, 4, '2026-09-02', 'Chennai'),
(3, 101, 'InvoiceBot', 'Finance', 125, 8, '2026-09-03', 'Chennai'),
(4, 102, 'DataSyncBot', 'IT', 200, 10, '2026-09-01', 'Bangalore'),
(5, 102, 'DataSyncBot', 'IT', 210, 5, '2026-09-02', 'Bangalore'),
(6, 103, 'EmailScraper', 'IT', 150, 1, '2026-09-01', 'Bangalore'),
(7, 103, 'EmailScraper', 'IT', 160, 3, '2026-09-02', 'Bangalore'),
(8, 104, 'HRApplicantBot', 'HR', 90, 1, '2026-09-01', 'Coimbatore'),
(9, 104, 'HRApplicantBot', 'HR', 95, 2, '2026-09-02', 'Coimbatore'),
(10, 104, 'HRApplicantBot', 'HR', 85, 6, '2026-09-03', 'Coimbatore');