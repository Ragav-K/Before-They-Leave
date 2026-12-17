-- Which contract and tenure groups account for most exposure?
SELECT coalesce(contract,'All') AS term, coalesce(tenure_band,'All') AS months,
       count(*) AS customers, avg(churn_flag) AS churn_rate,
       sum(monthly_charges) AS charge_proxy, sum(exposure) AS churn_proxy,
       sum(exposure)/nullif((SELECT sum(exposure) FROM telco.metrics),0) AS share
FROM telco.metrics
GROUP BY GROUPING SETS ((contract),(tenure_band),(contract,tenure_band))
ORDER BY churn_proxy DESC;
