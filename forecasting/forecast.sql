-- Input contains one row per consecutive day starting at zero.
WITH forecasts AS (
 SELECT day, units,
        lag(units) OVER (ORDER BY day) AS yesterday,
        lag(units,7) OVER (ORDER BY day) AS last_week,
        avg(units) OVER (PARTITION BY day % 7 ORDER BY day
                         ROWS BETWEEN 4 PRECEDING AND 1 PRECEDING) AS weekday_mean
 FROM demand
)
SELECT * FROM forecasts WHERE day >= 280 ORDER BY day;
