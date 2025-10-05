-- SQL queries for retrieving insights
SELECT * 
FROM customers;

SELECT * 
FROM products;

SELECT product_id, product_name, price
FROM products
WHERE category = 'Drinks';

SELECT p.product_name,
       SUM(p.price * o.quantity) AS total_revenue
FROM orders o
JOIN products p ON o.product_id = p.product_id
GROUP BY p.product_name;

SELECT AVG(price) AS average_price
FROM products;


SELECT * 
FROM orders
ORDER BY order_date DESC;

SELECT COUNT(*) AS total_orders
FROM orders;

SELECT o.order_id,
       c.name AS customer_name,
       c.email,
       p.product_name,
       p.category,
       o.quantity,
       o.order_date,
       (p.price * o.quantity) AS total_price
FROM orders o
INNER JOIN customers c ON o.customer_id = c.customer_id
INNER JOIN products p ON o.product_id = p.product_id;

SELECT c.customer_id,
       c.name,
       c.email,
       o.order_id,
       o.order_date,
       o.quantity
FROM customers c
LEFT JOIN orders o ON c.customer_id = o.customer_id;

-- left join for all data 
SELECT p.product_id,
       p.product_name,
       p.category,
       p.price,
       o.order_id,
       o.quantity
FROM products p
LEFT JOIN orders o ON p.product_id = o.product_id;