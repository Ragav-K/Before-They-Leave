-- Among sizable groups above the overall rate, where is exposure concentrated?
WITH segments AS (
    SELECT contract, tenure_band, count(*) AS customers,
           avg(churn_flag) AS rate, sum(exposure) AS proxy
    FROM telco.metrics GROUP BY contract, tenure_band HAVING count(*) >= 100
), benchmark AS (
    SELECT avg(churn_flag) AS baseline FROM telco.metrics
)
SELECT s.*, rate - baseline AS rate_gap,
       dense_rank() OVER (ORDER BY proxy DESC) AS priority
FROM segments s JOIN benchmark b ON s.rate > b.baseline
ORDER BY priority;
