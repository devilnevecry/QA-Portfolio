-- =============================================================================
-- SQL-запросы для тестирования данных (QA / Data Validation)
-- БД: см. schema.sql. Синтаксис: MySQL 8 / MariaDB 10.
--
-- Каждый запрос содержит комментарий «Цель» — какую проверку QA он выполняет.
-- =============================================================================

-- -----------------------------------------------------------------------------
-- 1. БАЗОВЫЕ ВЫБОРКИ
-- -----------------------------------------------------------------------------

-- 1.1. Цель: проверить, что в каталоге отображаются только активные товары.
SELECT id, sku, name, price, stock_qty
FROM products
WHERE is_active = 1
ORDER BY name;

-- 1.2. Цель: проверить, что цена не может быть отрицательной (уровень БД).
-- Ожидается: 0 строк. Если строки есть — нарушение CHECK-ограничения.
SELECT id, name, price
FROM products
WHERE price < 0;

-- 1.3. Цель: найти товары с нулевым остатком, но активные (потенциальный баг витрины).
-- Ожидается: товар SKU-003 (Anomaly #4 из schema.sql).
SELECT id, sku, name, stock_qty, is_active
FROM products
WHERE stock_qty = 0 AND is_active = 1;

-- -----------------------------------------------------------------------------
-- 2. СОЕДИНЕНИЯ (JOIN)
-- -----------------------------------------------------------------------------

-- 2.1. Цель: сверить заказы с покупателями и статусами оплат.
-- INNER JOIN для покупателей + LEFT JOIN для платежей: важно видеть заказы без оплаты.
SELECT
    o.id            AS order_id,
    c.full_name     AS customer,
    c.email,
    o.status        AS order_status,
    p.status        AS payment_status,
    p.amount        AS paid_amount,
    o.total_amount  AS order_amount
FROM orders o
JOIN customers c ON c.id = o.customer_id
LEFT JOIN payments p ON p.order_id = o.id
ORDER BY o.id;

-- 2.2. Цель: получить развёрнутую информацию о позициях заказа (проверка витрины заказа).
-- Три таблицы: orders → order_items → products.
SELECT
    o.id            AS order_id,
    o.status,
    pr.sku,
    pr.name         AS product_name,
    oi.qty,
    oi.unit_price,
    oi.qty * oi.unit_price AS line_total,
    cat.name        AS category
FROM orders o
JOIN order_items oi ON oi.order_id = o.id
JOIN products pr    ON pr.id = oi.product_id
JOIN categories cat ON cat.id = pr.category_id
ORDER BY o.id, pr.name;

-- 2.3. Цель: найти заказы, для которых нет платежа (LEFT JOIN + IS NULL).
-- Исключаем статус 'new' — для него оплата ещё не ожидается.
-- Ожидается: заказ №10 (Anomaly #3 из schema.sql).
SELECT o.id, o.status, o.total_amount, o.created_at
FROM orders o
LEFT JOIN payments p ON p.order_id = o.id
WHERE p.id IS NULL
  AND o.status NOT IN ('new', 'cancelled')
ORDER BY o.id;

-- -----------------------------------------------------------------------------
-- 3. АГРЕГАЦИЯ (GROUP BY / HAVING)
-- -----------------------------------------------------------------------------

-- 3.1. Цель: проверить выручку по категориям и отсечь мелкие категории.
-- HAVING фильтрует уже после агрегации (в отличие от WHERE).
SELECT
    cat.name                          AS category,
    COUNT(DISTINCT o.id)              AS orders_count,
    SUM(oi.qty)                       AS units_sold,
    ROUND(SUM(oi.qty * oi.unit_price), 2) AS revenue
FROM order_items oi
JOIN orders o    ON o.id = oi.order_id
JOIN products pr ON pr.id = oi.product_id
JOIN categories cat ON cat.id = pr.category_id
WHERE o.status IN ('paid', 'shipped')
GROUP BY cat.id, cat.name
HAVING SUM(oi.qty * oi.unit_price) > 50
ORDER BY revenue DESC;

-- 3.2. Цель: проверить среднюю оценку товаров и вывести только «проблемные» ( < 3 ).
-- Ожидается: товары с id 3 (оценка 1) и 4 (оценка 2).
SELECT
    pr.name,
    ROUND(AVG(r.rating), 2) AS avg_rating,
    COUNT(r.id)             AS reviews_count
FROM reviews r
JOIN products pr ON pr.id = r.product_id
GROUP BY pr.id, pr.name
HAVING AVG(r.rating) < 3
ORDER BY avg_rating;

-- 3.3. Цель: проверить, что сумма платежа по заказу совпадает с суммой заказа.
-- Группируем платежи, сравниваем с total_amount через HAVING.
SELECT
    o.id,
    o.total_amount,
    SUM(p.amount) AS paid_sum
FROM orders o
JOIN payments p ON p.order_id = o.id
GROUP BY o.id, o.total_amount
HAVING ABS(SUM(p.amount) - o.total_amount) > 0.01;

-- -----------------------------------------------------------------------------
-- 4. ПОДЗАПРОСЫ
-- -----------------------------------------------------------------------------

-- 4.1. Цель: найти товары, которые ни разу не продавались (NOT IN).
SELECT id, sku, name, stock_qty
FROM products
WHERE id NOT IN (SELECT DISTINCT product_id FROM order_items)
ORDER BY name;

-- 4.2. Цель: найти покупателей, у которых есть отменённые заказы (IN).
SELECT id, full_name, email
FROM customers
WHERE id IN (
    SELECT customer_id FROM orders WHERE status = 'cancelled'
);

-- 4.3. Цель: correlated subquery — для каждого заказа посчитать долю от общей выручки.
SELECT
    o.id,
    o.total_amount,
    ROUND(
        100.0 * o.total_amount / (SELECT SUM(total_amount) FROM orders),
        2
    ) AS share_pct
FROM orders o
WHERE o.status = 'paid'
ORDER BY share_pct DESC;

-- 4.4. Цель: проверить, что у каждого заказа есть позиции (NOT EXISTS).
-- Ожидается: 0 строк. Если заказ без позиций — баг создания заказа.
SELECT o.id, o.status, o.total_amount
FROM orders o
WHERE NOT EXISTS (
    SELECT 1 FROM order_items oi WHERE oi.order_id = o.id
);

-- -----------------------------------------------------------------------------
-- 5. ОКОННЫЕ ФУНКЦИИ
-- -----------------------------------------------------------------------------

-- 5.1. Цель: получить последний заказ каждого покупателя (ROW_NUMBER).
SELECT *
FROM (
    SELECT
        o.id,
        c.full_name,
        o.status,
        o.total_amount,
        o.created_at,
        ROW_NUMBER() OVER (
            PARTITION BY o.customer_id ORDER BY o.created_at DESC
        ) AS rn
    FROM orders o
    JOIN customers c ON c.id = o.customer_id
) t
WHERE t.rn = 1
ORDER BY t.full_name;

-- 5.2. Цель: ранжировать товары по выручке (RANK) и сравнить с объёмом продаж (DENSE_RANK).
SELECT
    pr.name,
    SUM(oi.qty * oi.unit_price) AS revenue,
    RANK()       OVER (ORDER BY SUM(oi.qty * oi.unit_price) DESC) AS rank_with_gaps,
    DENSE_RANK() OVER (ORDER BY SUM(oi.qty * oi.unit_price) DESC) AS dense_rank
FROM order_items oi
JOIN products pr ON pr.id = oi.product_id
GROUP BY pr.id, pr.name;

-- 5.3. Цель: нарастающий итог по выручке (running total) — проверка отчётности.
SELECT
    DATE(created_at) AS order_date,
    total_amount,
    SUM(total_amount) OVER (
        ORDER BY created_at
        ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW
    ) AS running_total
FROM orders
WHERE status IN ('paid', 'shipped')
ORDER BY created_at;

-- -----------------------------------------------------------------------------
-- 6. CTE (ОБЩИЕ ТАБЛИЧНЫЕ ВЫРАЖЕНИЯ)
-- -----------------------------------------------------------------------------

-- 6.1. Цель: проанализировать покупателей с повторными заказами и средним чеком.
WITH customer_orders AS (
    SELECT
        customer_id,
        COUNT(*)               AS orders_count,
        AVG(total_amount)      AS avg_amount,
        MAX(created_at)        AS last_order_at
    FROM orders
    GROUP BY customer_id
)
SELECT
    c.full_name,
    c.email,
    co.orders_count,
    ROUND(co.avg_amount, 2) AS avg_amount,
    co.last_order_at
FROM customer_orders co
JOIN customers c ON c.id = co.customer_id
WHERE co.orders_count >= 2
ORDER BY co.orders_count DESC, co.avg_amount DESC;

-- 6.2. Цель: найти «подозрительные» заказы сразу по нескольким правилам (CTE + UNION).
WITH anomalies AS (
    SELECT o.id, 'Сумма не совпадает с позициями' AS issue
    FROM orders o
    JOIN (
        SELECT order_id, SUM(qty * unit_price) AS items_sum
        FROM order_items GROUP BY order_id
    ) s ON s.order_id = o.id
    WHERE ABS(s.items_sum - o.total_amount) > 0.01

    UNION ALL

    SELECT o.id, 'Отменён, но оплачен'
    FROM orders o
    JOIN payments p ON p.order_id = o.id
    WHERE o.status = 'cancelled' AND p.status = 'success'

    UNION ALL

    SELECT o.id, 'Оплачен, но без платежа'
    FROM orders o
    LEFT JOIN payments p ON p.order_id = o.id
    WHERE p.id IS NULL AND o.status IN ('paid', 'shipped')
)
SELECT a.id AS order_id, a.issue, o.status, o.total_amount
FROM anomalies a
JOIN orders o ON o.id = a.id
ORDER BY a.id;

-- -----------------------------------------------------------------------------
-- 7. ПРОВЕРКИ ЦЕЛОСТНОСТИ ДАННЫХ (DATA QA)
-- -----------------------------------------------------------------------------

-- 7.1. Цель: найти заказы, где total_amount ≠ сумме позиций.
-- Ожидается: заказ №4 (100.00 против 15.99) — Anomaly #1.
SELECT
    o.id,
    o.total_amount,
    SUM(oi.qty * oi.unit_price) AS items_sum,
    o.total_amount - SUM(oi.qty * oi.unit_price) AS diff
FROM orders o
JOIN order_items oi ON oi.order_id = o.id
GROUP BY o.id, o.total_amount
HAVING ABS(diff) > 0.01;

-- 7.2. Цель: найти отменённые заказы с успешной оплатой ( Anomaly #2 — заказ №5).
SELECT
    o.id,
    o.status       AS order_status,
    p.status       AS payment_status,
    p.amount
FROM orders o
JOIN payments p ON p.order_id = o.id
WHERE o.status = 'cancelled'
  AND p.status = 'success';

-- 7.3. Цель: проверить, что в позициях заказа цена совпадает с текущей ценой товара.
-- Расхождения допустимы, если цена менялась, — но их нужно видеть.
SELECT
    oi.order_id,
    pr.name,
    oi.unit_price AS price_in_order,
    pr.price      AS current_price
FROM order_items oi
JOIN products pr ON pr.id = oi.product_id
WHERE oi.unit_price <> pr.price;

-- 7.4. Цель: найти дубли в отзывах (один покупатель — несколько отзывов на товар).
SELECT
    product_id,
    customer_id,
    COUNT(*) AS review_count
FROM reviews
GROUP BY product_id, customer_id
HAVING COUNT(*) > 1;

-- 7.5. Цель: проверить наличие обязательных полей (NULL-проверка).
SELECT id, email, full_name, phone
FROM customers
WHERE phone IS NULL OR email IS NULL OR full_name IS NULL;

-- 7.6. Цель: проверить, что заблокированные пользователи не делали заказы.
SELECT o.id, c.full_name, c.is_blocked, o.status
FROM orders o
JOIN customers c ON c.id = o.customer_id
WHERE c.is_blocked = 1;

-- 7.7. Цель: проверить даты — checkout должен быть позже checkin.
-- Шаблон для таблицы бронирований (демонстрация на встроенных тестовых датах;
-- в реальной БД подставить имена полей своей таблицы).
SELECT
    id,
    checkin_date,
    checkout_date
FROM (
    SELECT 1 AS id, DATE('2018-01-01') AS checkin_date,
           DATE('2019-01-01') AS checkout_date
) AS demo_booking
WHERE checkout_date <= checkin_date;

-- -----------------------------------------------------------------------------
-- 8. ПРОИЗВОДИТЕЛЬНОСТЬ И ПЛАНЫ ЗАПРОСОВ
-- -----------------------------------------------------------------------------

-- 8.1. Цель: посмотреть план выполнения и убедиться в использовании индекса.
-- EXPLAIN SELECT * FROM orders WHERE customer_id = 1;
-- Ожидается: type = ref, key = idx_orders_customer.

-- 8.2. Цель: оценить селективность индекса (cardinality).
-- SHOW INDEX FROM orders;

-- 8.3. Итоговая проверка: сводка по всем заказам (контрольная выборка).
SELECT
    status,
    COUNT(*)        AS orders_count,
    SUM(total_amount) AS total_sum,
    MIN(created_at) AS first_order,
    MAX(created_at) AS last_order
FROM orders
GROUP BY status
ORDER BY orders_count DESC;
