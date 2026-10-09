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