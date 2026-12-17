CREATE OR REPLACE VIEW telco.metrics AS
SELECT *,
    (churn = 'Yes')::int AS churn_flag,
    CASE WHEN churn = 'Yes' THEN monthly_charges ELSE 0 END AS exposure,
    CASE WHEN tenure <= 12 THEN '0-12' WHEN tenure <= 24 THEN '13-24'
         WHEN tenure <= 48 THEN '25-48' ELSE '49+' END AS tenure_band,
    CASE WHEN monthly_charges < 35 THEN '<35' WHEN monthly_charges < 70 THEN '35-<70'
         WHEN monthly_charges < 90 THEN '70-<90' ELSE '90+' END AS charge_band
FROM telco.customer;
