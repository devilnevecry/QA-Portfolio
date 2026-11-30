-- =============================================================================
-- Схема тестовой БД интернет-магазина
-- Назначение: демонстрация SQL-навыков QA (проверка целостности данных,
-- корректности расчётов, поиск аномалий).
-- СУБД: MySQL 8 / MariaDB 10. Для PostgreSQL: AUTO_INCREMENT -> SERIAL,
--   TINYINT(1) -> BOOLEAN, ENUM -> TYPE + CHECK, BACKTICK -> двойные кавычки.
-- =============================================================================

DROP TABLE IF EXISTS reviews;
DROP TABLE IF EXISTS payments;
DROP TABLE IF EXISTS order_items;
DROP TABLE IF EXISTS orders;
DROP TABLE IF EXISTS customers;
DROP TABLE IF EXISTS products;
DROP TABLE IF EXISTS categories;

-- -----------------------------------------------------------------------------
-- Справочник категорий
-- -----------------------------------------------------------------------------
CREATE TABLE categories (
    id          INT PRIMARY KEY AUTO_INCREMENT,
    name        VARCHAR(100) NOT NULL UNIQUE,
    parent_id   INT NULL,
    is_active   TINYINT(1) NOT NULL DEFAULT 1,
    created_at  TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (parent_id) REFERENCES categories(id)
);

-- -----------------------------------------------------------------------------
-- Товары
-- -----------------------------------------------------------------------------
CREATE TABLE products (
    id          INT PRIMARY KEY AUTO_INCREMENT,
    category_id INT NOT NULL,
    sku         VARCHAR(50) NOT NULL UNIQUE,
    name        VARCHAR(255) NOT NULL,
    price       DECIMAL(10,2) NOT NULL CHECK (price >= 0),
    stock_qty   INT NOT NULL DEFAULT 0 CHECK (stock_qty >= 0),
    is_active   TINYINT(1) NOT NULL DEFAULT 1,
    created_at  TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (category_id) REFERENCES categories(id)
);

-- -----------------------------------------------------------------------------
-- Покупатели
-- -----------------------------------------------------------------------------
CREATE TABLE customers (
    id            INT PRIMARY KEY AUTO_INCREMENT,
    email         VARCHAR(255) NOT NULL UNIQUE,
    full_name     VARCHAR(255) NOT NULL,
    phone         VARCHAR(30) NULL,
    is_blocked    TINYINT(1) NOT NULL DEFAULT 0,
    registered_at DATETIME NOT NULL
);

-- -----------------------------------------------------------------------------
-- Заказы
-- -----------------------------------------------------------------------------
CREATE TABLE orders (
    id           INT PRIMARY KEY AUTO_INCREMENT,
    customer_id  INT NOT NULL,
    status       ENUM('new','paid','shipped','cancelled','refunded') NOT NULL DEFAULT 'new',
    total_amount DECIMAL(10,2) NOT NULL CHECK (total_amount >= 0),
    created_at   DATETIME NOT NULL,
    FOREIGN KEY (customer_id) REFERENCES customers(id)
);

-- -----------------------------------------------------------------------------
-- Позиции заказа
-- -----------------------------------------------------------------------------
CREATE TABLE order_items (
    id         INT PRIMARY KEY AUTO_INCREMENT,
    order_id   INT NOT NULL,
    product_id INT NOT NULL,
    qty        INT NOT NULL CHECK (qty > 0),
    unit_price DECIMAL(10,2) NOT NULL CHECK (unit_price >= 0),
    FOREIGN KEY (order_id) REFERENCES orders(id),
    FOREIGN KEY (product_id) REFERENCES products(id),
    UNIQUE KEY uq_order_product (order_id, product_id)
);

-- -----------------------------------------------------------------------------
-- Платежи
-- -----------------------------------------------------------------------------
CREATE TABLE payments (
    id       INT PRIMARY KEY AUTO_INCREMENT,
    order_id INT NOT NULL,
    method   ENUM('card','sbp','wallet') NOT NULL,
    amount   DECIMAL(10,2) NOT NULL,
    status   ENUM('pending','success','failed','refunded') NOT NULL,
    paid_at  DATETIME NULL,
    FOREIGN KEY (order_id) REFERENCES orders(id)
);

-- -----------------------------------------------------------------------------
-- Отзывы
-- -----------------------------------------------------------------------------
CREATE TABLE reviews (
    id           INT PRIMARY KEY AUTO_INCREMENT,
    product_id   INT NOT NULL,
    customer_id  INT NOT NULL,
    rating       TINYINT NOT NULL CHECK (rating BETWEEN 1 AND 5),
    comment      TEXT NULL,
    is_moderated TINYINT(1) NOT NULL DEFAULT 0,
    created_at   DATETIME NOT NULL,
    FOREIGN KEY (product_id) REFERENCES products(id),
    FOREIGN KEY (customer_id) REFERENCES customers(id)
);

-- =============================================================================
-- ТЕСТОВЫЕ ДАННЫЕ
-- Внимание: данные содержат намеренные аномалии для демонстрации QA-запросов:
--   • заказ №4: total_amount (100.00) ≠ сумме позиций (15.99);
--   • заказ №5: отменён, но платёж success;
--   • заказ №10: статус paid, но платежа нет;
--   • товар №3: stock_qty = 0, но is_active = 1;
--   • отзывы №4 и №6: не промодерированы;
--   • покупатель №5: заблокирован.
-- =============================================================================

INSERT INTO categories (id, name, parent_id, is_active) VALUES
    (1, 'Electronics', NULL, 1),
    (2, 'Accessories', NULL, 1),
    (3, 'Home', NULL, 1),
    (4, 'Archive', NULL, 0);

INSERT INTO products (id, category_id, sku, name, price, stock_qty, is_active) VALUES
    (1,  2, 'SKU-001', 'Sauce Labs Backpack',            29.99, 10,  1),
    (2,  2, 'SKU-002', 'Sauce Labs Bike Light',           9.99, 25,  1),
    (3,  2, 'SKU-003', 'Sauce Labs Bolt T-Shirt',        15.99,  0,  1),
    (4,  2, 'SKU-004', 'Sauce Labs Fleece Jacket',       49.99,  8,  1),
    (5,  2, 'SKU-005', 'Sauce Labs Onesie',               7.99, 30,  1),
    (6,  2, 'SKU-006', 'Test.allTheThings() T-Shirt',    15.99, 12,  1),
    (7,  1, 'SKU-007', 'Wireless Mouse',                 24.50, 15,  1),
    (8,  3, 'SKU-008', 'Desk Lamp',                      19.99,  6,  1),
    (9,  2, 'SKU-009', 'USB Cable',                       4.99,100,  1),
    (10, 4, 'SKU-010', 'Old Product',                    12.00,  0,  0);

INSERT INTO customers (id, email, full_name, phone, is_blocked, registered_at) VALUES
    (1, 'ivan@example.com',   'Ivan Petrov',    '+79161234567', 0, '2025-01-10 09:00:00'),
    (2, 'anna@example.com',   'Anna Smith',     '+79167654321', 0, '2025-02-15 11:30:00'),
    (3, 'petr@example.com',   'Petr Ivanov',    NULL,           0, '2025-03-01 14:00:00'),
    (4, 'maria@example.com',  'Maria Volkova',  '+79163334455', 0, '2025-04-12 10:15:00'),
    (5, 'blocked@example.com','Blocked User',   '+79160000000', 1, '2025-05-01 08:00:00'),
    (6, 'nikita@example.com', 'Nikita Orlov',   '+79167778899', 0, '2025-06-20 16:45:00'),
    (7, 'olga@example.com',   'Olga Smirnova',  '+79165556677', 0, '2025-07-05 12:00:00');

INSERT INTO orders (id, customer_id, status, total_amount, created_at) VALUES
    (1,  1, 'paid',      29.99,  '2026-01-05 10:00:00'),
    (2,  2, 'shipped',   39.98,  '2026-01-06 11:20:00'),
    (3,  3, 'new',        7.99,  '2026-01-07 09:15:00'),
    (4,  4, 'paid',     100.00,  '2026-01-08 13:40:00'),
    (5,  1, 'cancelled', 19.99,  '2026-01-09 15:10:00'),
    (6,  6, 'paid',      70.97,  '2026-01-10 17:25:00'),
    (7,  7, 'paid',      24.50,  '2026-01-11 09:50:00'),
    (8,  2, 'new',       12.00,  '2026-01-12 10:05:00'),
    (9,  3, 'refunded',  19.99,  '2026-01-13 14:30:00'),
    (10, 7, 'paid',       9.99,  '2026-01-14 16:00:00');

INSERT INTO order_items (id, order_id, product_id, qty, unit_price) VALUES
    (1,   1, 1, 1, 29.99),
    (2,   2, 1, 1, 29.99),
    (3,   2, 2, 1,  9.99),
    (4,   3, 5, 1,  7.99),
    (5,   4, 3, 1, 15.99),
    (6,   5, 8, 1, 19.99),
    (7,   6, 4, 1, 49.99),
    (8,   6, 9, 1,  4.99),
    (9,   6, 6, 1, 15.99),
    (10,  7, 7, 1, 24.50),
    (11,  9, 8, 1, 19.99),
    (12, 10, 2, 1,  9.99);

INSERT INTO payments (id, order_id, method, amount, status, paid_at) VALUES
    (1,  1, 'card',  29.99, 'success',  '2026-01-05 10:01:00'),
    (2,  2, 'card',  39.98, 'success',  '2026-01-06 11:21:00'),
    (3,  4, 'sbp',  100.00, 'success',  '2026-01-08 13:41:00'),
    (4,  5, 'card',  19.99, 'success',  '2026-01-09 15:11:00'),
    (5,  6, 'card',  70.97, 'success',  '2026-01-10 17:26:00'),
    (6,  7, 'wallet',24.50, 'success',  '2026-01-11 09:51:00'),
    (7,  9, 'card',  19.99, 'refunded', '2026-01-13 14:31:00');

INSERT INTO reviews (id, product_id, customer_id, rating, comment, is_moderated, created_at) VALUES
    (1, 1, 1, 5, 'Отличный рюкзак',        1, '2026-01-15 10:00:00'),
    (2, 1, 2, 4, 'Хорошее качество',       1, '2026-01-16 11:00:00'),
    (3, 2, 3, 3, 'Нормально',              1, '2026-01-17 12:00:00'),
    (4, 5, 4, 5, 'Очень милый.',           0, '2026-01-18 13:00:00'),
    (5, 4, 6, 2, 'Размер не подошёл',      1, '2026-01-19 14:00:00'),
    (6, 3, 7, 1, 'Ужасное качество',       0, '2026-01-20 15:00:00'),
    (7, 8, 2, 4, 'Светит ярко',            1, '2026-01-21 16:00:00'),
    (8, 7, 1, 5, 'Работает отлично',       1, '2026-01-22 17:00:00');

-- Полезные индексы для демонстрации планов запросов
CREATE INDEX idx_orders_customer ON orders(customer_id);
CREATE INDEX idx_order_items_order ON order_items(order_id);
CREATE INDEX idx_payments_order ON payments(order_id);
CREATE INDEX idx_products_category ON products(category_id);

-- Проверка загрузки
SELECT 'schema.sql: таблицы и данные созданы' AS status;
