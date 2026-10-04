-- Schema and Dataset Setup: E-Commerce Orders Table
CREATE TABLE IF NOT EXISTS orders (
    order_id INT PRIMARY KEY,
    customer VARCHAR(50) NOT NULL,
    product VARCHAR(50) NOT NULL,
    category VARCHAR(50) NOT NULL,
    city VARCHAR(50) NOT NULL,
    amount DECIMAL(10, 2) NOT NULL
);

INSERT INTO orders (order_id, customer, product, category, city, amount) VALUES
(1001, 'Arun', 'Laptop', 'Electronics', 'Chennai', 65000),
(1002, 'Priya', 'Phone', 'Electronics', 'Bangalore', 35000),
(1003, 'Rahul', 'Chair', 'Furniture', 'Chennai', 12000),
(1004, 'Meena', 'Laptop', 'Electronics', 'Coimbatore', 72000),
(1005, 'Karthik', 'Table', 'Furniture', 'Bangalore', 18000),
(1006, 'Divya', 'Phone', 'Electronics', 'Chennai', 42000),
(1007, 'Sanjay', 'Headset', 'Electronics', 'Coimbatore', 5000),
(1008, 'Anitha', 'Chair', 'Furniture', 'Chennai', 15000);