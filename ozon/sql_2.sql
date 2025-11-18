--Найти клиентов, у которых:
--
--первая (минимальная) покупка — театр
--
--последняя (максимальная) покупка — кино
--
--Таблица: client_id, type_, purchase_date.

WITH ranked AS (
    SELECT
        client_id,
        type_,
        purchase_date,
        MIN(purchase_date) OVER (PARTITION BY client_id) AS min_date,
        MAX(purchase_date) OVER (PARTITION BY client_id) AS max_date
    FROM table_
)
SELECT DISTINCT client_id
FROM ranked
WHERE (purchase_date = min_date AND type_ = 'theatre')
   OR (purchase_date = max_date AND type_ = 'cinema')
GROUP BY client_id
HAVING COUNT(DISTINCT type_) = 2;


--Or can be

WITH ranked AS (
    SELECT
        client_id,
        type_,
        purchase_date,
        MIN(purchase_date) OVER (PARTITION BY client_id) AS min_date,
        MAX(purchase_date) OVER (PARTITION BY client_id) AS max_date
    FROM table_
)
SELECT client_id
FROM ranked
GROUP BY client_id
HAVING
    SUM(CASE WHEN purchase_date = min_date AND type_ = 'theatre' THEN 1 END) = 1
    AND
    SUM(CASE WHEN purchase_date = max_date AND type_ = 'cinema' THEN 1 END) = 1;

-- or can be

SELECT client_id
FROM purchases
GROUP BY client_id
HAVING
    MIN(purchase_date) = MIN(CASE WHEN type_ = 'theatre' THEN purchase_date END)
    AND
    MAX(purchase_date) = MAX(CASE WHEN type_ = 'cinema' THEN purchase_date END);