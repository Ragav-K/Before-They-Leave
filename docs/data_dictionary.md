# Customer fields

Source names map case-insensitively to these snake_case fields. Trim text, standardize category case against observed labels and reject unfamiliar categories. Never drop duplicates silently.

| Fields | Definition and rules |
|---|---|
| customer_id | Four digits, hyphen and five uppercase letters. Unique and required |
| gender, senior_citizen | Recorded Female/Male and 0/1 indicator |
| partner, dependents | Yes/No household indicators |
| tenure | Nonnegative whole months |
| phone_service, multiple_lines | Yes/No, with No phone service required for ineligible lines |
| internet_service | DSL, Fiber optic or No |
| online_security, online_backup, device_protection, tech_support, streaming_tv, streaming_movies | Yes/No for internet customers and No internet service otherwise |
| contract | Month-to-month, One year or Two year |
| paperless_billing | Yes/No |
| payment_method | Electronic check, Mailed check, Bank transfer (automatic) or Credit card (automatic) |
| monthly_charges, total_charges | Nonnegative amounts to two decimals. Only total may be unknown. Eleven blanks at tenure zero may reflect onboarding, but no ledger establishes a zero balance. Keep nulls and retain customers |
| churn, churn_flag | Source Yes/No and derived 1/0 |
| tenure_band | 0–12, 13–24, 25–48 and 49+ months separate first and second years and pool mature accounts |
| charge_band | Cut at 35, 70 and 90 inclusive on the lower side of each new band. Rounded sample quartiles of 35.50, 70.35 and 89.85 keep groups comparable in size |
| service_mix | Internet type paired with tech support to compare support within eligible plans |

Exposure equals monthly charges for churned rows and zero otherwise. Mean charge includes every customer in a group. Rates in CSV files are fractions.
