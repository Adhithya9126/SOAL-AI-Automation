-- MASTER SQL SCHEMA: SOAL AI AUTOMATION
-- Extracted from SQL_TABLES_SOAL_AI_AUTOMATION.docx

CREATE TABLE IF NOT EXISTS Employee (
    emp_id INT PRIMARY KEY,
    name VARCHAR(50) NOT NULL,
    department VARCHAR(50) NOT NULL,
    salary DECIMAL(10, 2) NOT NULL,
    experience INT NOT NULL,
    location VARCHAR(50) NOT NULL
);

INSERT INTO Employee VALUES
(101, 'Arun', 'AI', 65000, 2, 'Chennai'),
(102, 'Priya', 'Data', 72000, 3, 'Bangalore'),
(103, 'Rahul', 'AI', 58000, 1, 'Coimbatore'),
(104, 'Meena', 'HR', 50000, 4, 'Chennai'),
(105, 'Karthik', 'Data', 85000, 5, 'Bangalore'),
(106, 'Divya', 'AI', 78000, 4, 'Chennai'),
(107, 'Sanjay', 'Web', 45000, 1, 'Coimbatore'),
(108, 'Anitha', 'Data', 69000, 2, 'Chennai');

CREATE TABLE IF NOT EXISTS Projects (
    project_id VARCHAR(10) PRIMARY KEY,
    project_name VARCHAR(100) NOT NULL,
    department VARCHAR(50) NOT NULL,
    client_name VARCHAR(50),
    budget DECIMAL(12, 2) NOT NULL,
    emp_id INT,
    status VARCHAR(20) NOT NULL,
    FOREIGN KEY (emp_id) REFERENCES Employee(emp_id)
);

INSERT INTO Projects VALUES
('P201', 'Smart Chatbot', 'AI', 'TCS', 250000, 101, 'Completed'),
('P202', 'Fraud Detection', 'Data', 'HDFC', 400000, 102, 'Ongoing'),
('P203', 'HR Analytics Dashboard', 'HR', 'Infosys', 150000, 104, 'Completed'),
('P204', 'Recommendation Engine', 'Data', 'Flipkart', 350000, 105, 'Ongoing'),
('P205', 'Vision System', 'AI', 'Zoho', 300000, 106, 'Ongoing'),
('P206', 'Website Revamp', 'Web', 'L&T', 120000, 107, 'Completed'),
('P207', 'Customer Segmentation', 'Data', NULL, 180000, 108, 'Ongoing'),
('P208', 'AI Voice Assistant', 'AI', 'Freshworks', 500000, 101, 'Ongoing'),
('P209', 'Resume Parser', 'HR', NULL, 90000, NULL, 'Proposed');

CREATE TABLE IF NOT EXISTS Bot_Logs (
    log_id INT PRIMARY KEY,
    bot_id VARCHAR(10) NOT NULL,
    bot_name VARCHAR(50) NOT NULL,
    department VARCHAR(50) NOT NULL,
    tasks_completed INT NOT NULL,
    failed_tasks INT NOT NULL,
    execution_date DATE NOT NULL,
    location VARCHAR(50) NOT NULL
);

INSERT INTO Bot_Logs VALUES
(1, 'B01', 'InvoiceBot', 'Finance', 120, 5, '2026-08-20', 'Chennai'),
(2, 'B02', 'HRBot', 'HR', 80, 12, '2026-08-20', 'Chennai'),
(3, 'B01', 'InvoiceBot', 'Finance', 150, 2, '2026-08-21', 'Chennai'),
(4, 'B03', 'DataScraper', 'Data', 200, 20, '2026-08-20', 'Bangalore'),
(5, 'B03', 'DataScraper', 'Data', 210, 8, '2026-08-21', 'Bangalore'),
(6, 'B04', 'SupportBot', 'AI', 95, 0, '2026-08-20', 'Coimbatore'),
(7, 'B04', 'SupportBot', 'AI', 100, 1, '2026-08-21', 'Coimbatore'),
(8, 'B02', 'HRBot', 'HR', 90, 3, '2026-08-21', 'Chennai');

CREATE TABLE IF NOT EXISTS Model_Registry (
    model_id VARCHAR(10) PRIMARY KEY,
    model_name VARCHAR(50) NOT NULL,
    department VARCHAR(50) NOT NULL,
    accuracy DECIMAL(5, 2) NOT NULL,
    training_hours DECIMAL(6, 2) NOT NULL,
    dataset_size INT NOT NULL,
    cost DECIMAL(10, 2) NOT NULL
);

INSERT INTO Model_Registry VALUES
('M01', 'BERT-Chat', 'AI', 92.5, 120, 50000, 80000),
('M02', 'YOLO-Vision', 'AI', 88.0, 200, 80000, 120000),
('M03', 'XGBoost-Fraud', 'Data', 95.2, 80, 30000, 60000),
('M04', 'LSTM-Forecast', 'Data', 76.5, 150, 45000, 75000),
('M05', 'Resume-Parser', 'HR', 82.3, 60, 20000, 40000),
('M06', 'GPT-Finetune', 'AI', 91.0, 300, 100000, 200000),
('M07', 'KMeans-Segment', 'Data', 68.0, 40, 15000, 30000),
('M08', 'Web-Classifier', 'Web', 79.5, 50, 25000, 35000);