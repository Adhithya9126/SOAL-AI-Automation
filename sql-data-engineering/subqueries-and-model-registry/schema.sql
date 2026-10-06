-- Schema and Dataset Setup: Model_Registry Table
CREATE TABLE IF NOT EXISTS Model_Registry (
    model_id INT PRIMARY KEY,
    model_name VARCHAR(100) NOT NULL,
    department VARCHAR(50) NOT NULL,
    accuracy DECIMAL(5, 2) NOT NULL,
    training_hours DECIMAL(6, 2) NOT NULL,
    dataset_size INT NOT NULL,
    cost DECIMAL(10, 2) NOT NULL
);

INSERT INTO Model_Registry (model_id, model_name, department, accuracy, training_hours, dataset_size, cost) VALUES
(1, 'Customer Churn Predictor', 'Data', 88.50, 14.50, 50000, 12000.00),
(2, 'Sentiment Classifier', 'AI', 92.30, 24.00, 120000, 25000.00),
(3, 'Resume Screener', 'HR', 79.00, 8.00, 20000, 7000.00),
(4, 'Inventory Forecasting', 'Data', 84.00, 18.50, 75000, 15000.00),
(5, 'Object Detector', 'AI', 94.80, 48.00, 300000, 50000.00),
(6, 'Employee Attrition', 'HR', 81.50, 10.00, 25000, 9000.00),
(7, 'Recommendation Engine', 'AI', 91.00, 32.00, 200000, 35000.00),
(8, 'Lead Scoring Engine', 'Web', 76.50, 6.50, 15000, 5500.00);