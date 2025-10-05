-- SQL script to insert sample data
INSERT INTO customers (name, email, join_date) VALUES
('Alice Johnson', 'alice.johnson@example.com', '2024-01-15'),
('Brian Smith', 'brian.smith@example.com', '2024-02-10'),
('Catherine Lee', 'catherine.lee@example.com', '2024-03-05'),
('David Kim', 'david.kim@example.com', '2024-03-20'),
('Emily Davis', 'emily.davis@example.com', '2024-04-01');

INSERT INTO products (product_name, category, price) VALUES
('Coca Cola 500ml', 'Drinks', 1.50),
('Pepsi 500ml', 'Drinks', 1.40),
('Bread Loaf', 'Bakery', 2.00),
('Apples 1kg', 'Fruits', 3.50),
('Milk 1L', 'Dairy', 1.80);


INSERT INTO orders (customer_id, product_id, quantity, order_date) VALUES
(1, 1, 2, '2024-04-05'),  -- Alice buys 2 Coca Cola
(2, 3, 1, '2024-04-06'),  -- Brian buys 1 Bread
(3, 4, 3, '2024-04-06'),  -- Catherine buys 3 kg Apples
(4, 2, 4, '2024-04-07'),  -- David buys 4 Pepsi
(5, 5, 2, '2024-04-07');  -- Emily buys 2 Milk

