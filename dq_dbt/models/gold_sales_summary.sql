SELECT
    order_date,
    SUM(amount) AS total_sales,
    COUNT(order_id) AS total_orders
FROM {{ ref('silver_orders') }}
GROUP BY order_date