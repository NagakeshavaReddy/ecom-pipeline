SELECT 
    u.user_id,
    u.name,
    u.email,
    o.order_id,
    o.order_date,
    p.product_name,
    p.category,
    oi.quantity,
    oi.line_total,
    pay.payment_method,
    pay.payment_status,
    pay.payment_date
FROM 
    users u
    INNER JOIN orders o ON u.user_id = o.user_id
    INNER JOIN order_items oi ON o.order_id = oi.order_id
    INNER JOIN products p ON oi.product_id = p.product_id
    INNER JOIN payments pay ON o.order_id = pay.order_id
WHERE 
    pay.payment_status = 'Completed'
ORDER BY 
    o.order_date DESC,
    u.user_id ASC
LIMIT 50;