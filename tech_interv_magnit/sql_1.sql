-- Выбрать юзера из таблицы которые смотрели видео на дату
SELECT COUNT(video_id), user_id, date FROM table_
GROUP BY date
ORDER BY date DESC
