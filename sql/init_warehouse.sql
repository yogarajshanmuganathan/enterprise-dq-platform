CREATE SCHEMA IF NOT EXISTS bronze;
CREATE SCHEMA IF NOT EXISTS silver;
CREATE SCHEMA IF NOT EXISTS gold;
CREATE SCHEMA IF NOT EXISTS metadata;

-- Bronze raw layer
CREATE TABLE IF NOT EXISTS bronze.orders (
    order_id INT,
    order_date DATE,
    customer_id INT,
    amount NUMERIC,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Watermark table
CREATE TABLE IF NOT EXISTS metadata.watermark_control (
    pipeline_name VARCHAR(100) PRIMARY KEY,
    last_processed_timestamp TIMESTAMP
);

-- Pipeline run tracking
CREATE TABLE IF NOT EXISTS metadata.pipeline_runs (
    id SERIAL PRIMARY KEY,
    pipeline_name VARCHAR(100),
    start_time TIMESTAMP,
    end_time TIMESTAMP,
    status VARCHAR(20),
    rows_processed INT
);