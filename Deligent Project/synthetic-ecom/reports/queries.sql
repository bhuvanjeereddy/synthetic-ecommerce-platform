-- Query 1: Top 10 Customers by Lifetime Value (LTV)
SELECT 
    c.customer_id,
    c.first_name,
    c.last_name,
    c.email,
    COUNT(DISTINCT o.order_id) as total_orders,
    ROUND(SUM(o.total_amount), 2) as total_amount,
    ROUND(AVG(o.total_amount), 2) as avg_order_value
FROM customers c
LEFT JOIN orders o ON c.customer_id = o.customer_id
GROUP BY c.customer_id, c.first_name, c.last_name, c.email
ORDER BY total_amount DESC
LIMIT 10;

-- Query 2: Monthly Revenue Time Series (Last 24 Months)
WITH RECURSIVE months AS (
    SELECT date('now', '-23 months', 'start of month') as month
    UNION ALL
    SELECT date(month, '+1 month')
    FROM months
    WHERE month < date('now', 'start of month')
),
monthly_orders AS (
    SELECT 
        strftime('%Y-%m', order_date) as month,
        COUNT(DISTINCT order_id) as orders_count,
        ROUND(SUM(total_amount), 2) as total_revenue,
        ROUND(AVG(total_amount), 2) as avg_order_value
    FROM orders
    WHERE order_date >= date('now', '-23 months', 'start of month')
    GROUP BY strftime('%Y-%m', order_date)
)
SELECT 
    m.month,
    COALESCE(mo.orders_count, 0) as orders_count,
    COALESCE(mo.total_revenue, 0) as total_revenue,
    COALESCE(mo.avg_order_value, 0) as avg_order_value
FROM months m
LEFT JOIN monthly_orders mo ON m.month = mo.month
ORDER BY m.month;

-- Query 3: Top 10 Products by Revenue with Average Rating
SELECT 
    p.product_id,
    p.name,
    p.category,
    COALESCE(SUM(oi.quantity), 0) as total_quantity_sold,
    ROUND(COALESCE(SUM(oi.line_total), 0), 2) as total_revenue,
    ROUND(COALESCE(AVG(r.rating), 0), 2) as avg_rating,
    COUNT(DISTINCT r.review_id) as num_reviews
FROM products p
LEFT JOIN order_items oi ON p.product_id = oi.product_id
LEFT JOIN reviews r ON p.product_id = r.product_id
GROUP BY p.product_id, p.name, p.category
ORDER BY total_revenue DESC
LIMIT 10;

