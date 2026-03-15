-- 1. Count completed tasks
SELECT COUNT(*) FROM Tasks WHERE status='Completed';


-- 2. Average mood score per user
SELECT user_id, AVG(mood_level) AS avg_mood FROM Mood GROUP BY user_id;


-- 3. Learning progress summary
SELECT user_id, AVG(progress) AS avg_learning FROM Learning GROUP BY user_id;


-- 4. Task completion rate per user
SELECT user_id, (SUM(CASE WHEN status='Completed' THEN 1 ELSE 0 END)*100.0/COUNT(*)) AS completion_rate FROM Tasks GROUP BY user_id;