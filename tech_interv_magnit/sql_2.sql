
-- который выводит пользователей , которые смотрели 1 и 3 видео, но не смотрели 2-ое

SELECT u.user_id
FROM table_ u
WHERE u.user_id IN (SELECT user_id FROM table_ WHERE video_id = 1)   -- Смотрел видео 1
  AND u.user_id IN (SELECT user_id FROM table_ WHERE video_id = 3)   -- Смотрел видео 3
  AND u.user_id NOT IN (SELECT user_id FROM table_ WHERE video_id = 2) -- Не смотрел видео 2
ORDER BY u.user_id;
-- другое решение

SELECT user_id
FROM video_views
GROUP BY user_id
HAVING
    COUNT(CASE WHEN video_id = 1 THEN 1 END) > 0 AND  -- Смотрел видео 1
    COUNT(CASE WHEN video_id = 3 THEN 1 END) > 0 AND  -- Смотрел видео 3
    COUNT(CASE WHEN video_id = 2 THEN 1 END) = 0      -- Не смотрел видео 2
ORDER BY user_id;