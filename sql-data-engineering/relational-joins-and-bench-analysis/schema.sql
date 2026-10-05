-- Schema and Relational Dataset Setup: Employees & Projects Tables

CREATE TABLE IF NOT EXISTS employees (
    emp_id INT PRIMARY KEY,
    name VARCHAR(50) NOT NULL,
    department VARCHAR(50) NOT NULL,
    salary DECIMAL(10, 2) NOT NULL,
    experience INT NOT NULL,
    location VARCHAR(50) NOT NULL
);

CREATE TABLE IF NOT EXISTS projects (
    project_id INT PRIMARY KEY,
    project_name VARCHAR(100) NOT NULL,
    department VARCHAR(50) NOT NULL,
    client_name VARCHAR(50),
    budget DECIMAL(12, 2) NOT NULL,
    emp_id INT,
    status VARCHAR(20) NOT NULL,
    FOREIGN KEY (emp_id) REFERENCES employees(emp_id)
);

INSERT INTO employees (emp_id, name, department, salary, experience, location) VALUES
(101, 'Arun', 'AI', 65000, 2, 'Chennai'),
(102, 'Priya', 'Data', 72000, 3, 'Bangalore'),
(103, 'Rahul', 'AI', 58000, 1, 'Coimbatore'),
(104, 'Meena', 'HR', 50000, 4, 'Chennai'),
(105, 'Karthik', 'Data', 85000, 5, 'Bangalore'),
(106, 'Divya', 'AI', 78000, 4, 'Chennai'),
(107, 'Sanjay', 'Web', 45000, 1, 'Coimbatore'),
(108, 'Anitha', 'Data', 69000, 2, 'Chennai');

INSERT INTO projects (project_id, project_name, department, client_name, budget, emp_id, status) VALUES
(501, 'Chatbot Assistant', 'AI', 'Google', 120000, 101, 'Ongoing'),
(502, 'Fraud Detection System', 'Data', 'Amazon', 180000, 102, 'Ongoing'),
(503, 'HR Portal Automation', 'HR', 'Wipro', 45000, NULL, 'Completed'),
(504, 'Computer Vision Engine', 'AI', 'Tesla', 250000, 106, 'Ongoing'),
(505, 'Sales Analytics Dashboard', 'Data', 'Amazon', 95000, 105, 'Completed'),
(506, 'Web Platform Revamp', 'Web', 'Flipkart', 80000, 107, 'Ongoing'),
(507, 'Predictive Maintenance', 'AI', 'Google', 210000, NULL, 'Ongoing');