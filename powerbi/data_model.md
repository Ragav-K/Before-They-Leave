# Model

Import data/processed/Customers.csv as Customers. Each customer_id appears once. All attributes describe the same snapshot. No relationships are needed. Scenario is disconnected so a selection changes the assumption without filtering customers. Priorities.csv is a separate reconciliation extract. Joining it would repeat group totals across customers.

Use Text for IDs and labels including both bands. Use Whole Number for tenure, senior_citizen and churn_flag. Use Fixed Decimal Number with English (United States) parsing for monthly_charges and total_charges. Preserve null totals. Set IDs and flags to Don't summarize. Hide churn_flag after adding measures. Avoid churn slicers because they condition the denominator on the outcome.
