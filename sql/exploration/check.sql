-- Does the loaded snapshot match the source grain and missingness?
SELECT count(*) AS customers, count(DISTINCT customer_id) AS unique_ids,
       count(*) FILTER (WHERE total_charges IS NULL) AS unknown_totals,
       count(*) FILTER (WHERE total_charges IS NULL AND tenure > 0) AS review_count,
       min(tenure), max(tenure), sum(churn_flag) AS churned,
       avg(churn_flag) AS churn_rate, sum(monthly_charges) AS charge_proxy,
       sum(exposure) AS churn_proxy
FROM telco.metrics;
