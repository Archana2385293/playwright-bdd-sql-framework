INSERT INTO customers VALUES
 (1, 'Ananya Rao',   'ananya@example.com', 'Hyderabad'),
 (2, 'Kiran Kumar',  'kiran@example.com',  'Bengaluru'),
 (3, 'Meera Nair',   'meera@example.com',  'Hyderabad'),
 (4, 'Rohit Sharma', 'rohit@example.com',  'Pune'),
 (5, 'Sneha Patil',  'sneha@example.com',  'Pune');

INSERT INTO products VALUES
 (1, 'Backpack',   29.99),
 (2, 'Bike Light', 9.99),
 (3, 'T-Shirt',    15.99),
 (4, 'Onesie',     7.99);

INSERT INTO orders VALUES
 (101, 1, '2026-01-05', 'DELIVERED', 39.98),
 (102, 1, '2026-02-11', 'DELIVERED', 15.99),
 (103, 2, '2026-02-14', 'SHIPPED',   59.98),
 (104, 3, '2026-03-02', 'CANCELLED', 7.99),
 (105, 3, '2026-03-20', 'DELIVERED', 55.95),
 (106, 4, '2026-03-25', 'PLACED',    29.99);

INSERT INTO order_items VALUES
 (1, 101, 1, 1, 29.99),
 (2, 101, 2, 1, 9.99),
 (3, 102, 3, 1, 15.99),
 (4, 103, 1, 2, 29.99),
 (5, 104, 4, 1, 7.99),
 (6, 105, 3, 2, 15.99),
 (7, 105, 4, 3, 7.99),
 (8, 106, 1, 1, 29.99);
