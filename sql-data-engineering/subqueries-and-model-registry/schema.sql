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