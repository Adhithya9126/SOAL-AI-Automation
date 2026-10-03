-- Schema and Dataset Setup: Employees Table
CREATE TABLE IF NOT EXISTS employees (
    employee_id INT PRIMARY KEY,
    name VARCHAR(50) NOT NULL,
    department VARCHAR(50) NOT NULL,
    salary DECIMAL(10, 2) NOT NULL,
    experience INT NOT NULL,
    location VARCHAR(50) NOT NULL
);

INSERT INTO employees (employee_id, name, department, salary, experience, location) VALUES
(101, 'Arun', 'AI', 65000, 2, 'Chennai'),
(102, 'Priya', 'Data', 72000, 3, 'Bangalore'),
(103, 'Rahul', 'AI', 58000, 1, 'Coimbatore'),
(104, 'Meena', 'HR', 50000, 4, 'Chennai'),
(105, 'Karthik', 'Data', 85000, 5, 'Bangalore'),
(106, 'Divya', 'AI', 78000, 4, 'Chennai'),
(107, 'Sanjay', 'Web', 45000, 1, 'Coimbatore'),
(108, 'Anitha', 'Data', 69000, 2, 'Chennai');