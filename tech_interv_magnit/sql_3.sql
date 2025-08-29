--- вывести таблицу с юзер, датой и ид покупки , котоырй юзер совершил в первый день)
SELECT * FROM (SELECT user_id, MIN(transaction_date) as min_date FROM table_1 GROUP BY user_id) r1
LEFT JOIN table_1 r2 ON r1.min_date = r2.transaction_date
AND JOIN dict_products dp ON dp.id_product = r2.id_product