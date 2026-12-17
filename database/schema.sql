CREATE SCHEMA IF NOT EXISTS telco;
CREATE TABLE IF NOT EXISTS telco.customer (
    customer_id text PRIMARY KEY CHECK (customer_id ~ '^[0-9]{4}-[A-Z]{5}$'),
    gender text NOT NULL,
    senior_citizen smallint NOT NULL CHECK (senior_citizen IN (0,1)),
    partner text NOT NULL,
    dependents text NOT NULL,
    tenure integer NOT NULL CHECK (tenure >= 0),
    phone_service text NOT NULL,
    multiple_lines text NOT NULL,
    internet_service text NOT NULL,
    online_security text NOT NULL,
    online_backup text NOT NULL,
    device_protection text NOT NULL,
    tech_support text NOT NULL,
    streaming_tv text NOT NULL,
    streaming_movies text NOT NULL,
    contract text NOT NULL CHECK (contract IN ('Month-to-month','One year','Two year')),
    paperless_billing text NOT NULL,
    payment_method text NOT NULL,
    monthly_charges numeric(12,2) NOT NULL CHECK (monthly_charges >= 0),
    total_charges numeric(12,2) CHECK (total_charges >= 0),
    churn text NOT NULL CHECK (churn IN ('Yes','No'))
);
