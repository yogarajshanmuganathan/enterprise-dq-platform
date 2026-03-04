SELECT
    order_id,
    customer_name,
    order_date,
    amount,
    CASE
        WHEN amount > 1000 THEN 'HIGH'
        ELSE 'NORMAL'
    END AS order_category
FROM {{ source('bronze', 'orders') }}