-- How do churn and typical charges vary across each attribute? Never add across attributes.
SELECT attribute, segment, count(*) AS customers, sum(churn_flag) AS churned,
       round(avg(churn_flag),4) AS churn_rate, round(avg(monthly_charges),2) AS mean_charge,
       sum(exposure) AS monthly_proxy
FROM telco.metrics
CROSS JOIN LATERAL (VALUES
    ('contract', contract::text),
    ('tenure_band', tenure_band::text),
    ('payment_method', payment_method::text),
    ('charge_band', charge_band::text),
    ('internet_service', internet_service::text),
    ('gender', gender::text),
    ('senior_citizen', senior_citizen::text),
    ('partner', partner::text),
    ('dependents', dependents::text),
    ('tech_support', tech_support::text),
    ('online_security', online_security::text),
    ('churn', churn::text)
) AS groups(attribute,segment)
GROUP BY attribute,segment ORDER BY attribute,churn_rate DESC;
