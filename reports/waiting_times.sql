SELECT
    repo,
    avg(hours) AS average_hours,
    max(hours) AS worst
FROM waiting_times
WHERE day > current_date - 30
GROUP BY repo
ORDER BY average_hours DESC;

-- Reason of the sqlfluff exception (AM04): the dashboard shows every column of
-- the table, so the query must keep the star
SELECT * -- noqa: AM04
FROM waiting_times
WHERE repo = 'octo/demo';
