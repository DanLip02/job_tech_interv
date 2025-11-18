--"""
--Дана таблица purchases со следующими полями:
--
--client_id — идентификатор клиента
--
--type_ — тип покупки ('theatre', 'cinema', …)
--
--purchase_date — дата покупки
--
--Требуется:
--вывести всех клиентов, которые совершали покупки билетов в театр, но никогда не покупали билеты в кино.
--"""
SELECT client_id
FROM purchases
GROUP BY client_id
HAVING
    SUM(type_ = 'theatre') > 0       -- купил театр
    AND SUM(type_ = 'cinema') = 0;   -- не купил кино


--Or can be

SELECT client_id
FROM purchases
GROUP BY client_id
HAVING
    COUNT(CASE WHEN type_ = 'theatre' THEN 1 END) > 0
    AND
    COUNT(CASE WHEN type_ = 'cinema' THEN 1 END) = 0;

-- or can be

SELECT client_id
FROM purchases
GROUP BY client_id
HAVING
    COUNT(CASE type_ WHEN 'theatre' THEN 1 END) > 0
    AND COUNT(CASE type_ WHEN 'cinema' THEN 1 END) = 0;