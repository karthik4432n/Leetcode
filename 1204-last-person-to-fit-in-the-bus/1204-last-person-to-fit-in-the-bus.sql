SELECT person_name
FROM Queue q
WHERE (
    SELECT SUM(weight)
    FROM Queue p
    WHERE p.turn<=q.turn
) <= 1000
ORDER BY q.turn DESC
LIMIT 1;