# Two-minute technical walkthrough and recording script

Record only the Tableau presentation window. Start with no filters. For a shorter demonstration, skip the data preparation and implementation details.

**0–20 seconds · Overview**  
“Before They Leave explores where to start a retention experiment. These are 7,043 fictional IBM Telco customers. The 1,869 accounts labeled as churned represent 26.54% of the sample and 139,130.85 in monthly charges. That sum is a proxy for exposure.”

**20–40 seconds · Select Month-to-month**  
“Watch the customer count fall to 3,875 while churn rises to 42.71%. The first tenure band now shows 51.35%. My Python pipeline checked unique IDs and retained eleven blank total charges as unknown. Monthly charges were present, so those accounts still contribute to this calculation.” Click the bar again to reset.

**40–65 seconds · Churn comparisons**  
“Select Electronic check. Overall churn for that method is 45.29%. Within first-year monthly contracts it reaches 63.10%. It would be premature to blame payment processing. The data contains no failed-payment history. I would ask about billing clarity and compare plan mix.” Reset the bar.

**65–90 seconds · Monthly exposure**  
“On the exposure page, the highest charge band contributes slightly more than the band with the highest churn rate. Select zero to twelve months to inspect the mix. I packaged grouped counts and sums in Tableau Hyper. Dividing total churned by total customers keeps percentages weighted correctly through filtering.” Reset.

**90–120 seconds · Retention opportunities**  
“PostgreSQL ranks groups with at least 100 accounts and above-average churn. Select the 1,994 first-year monthly accounts. Their exposure is 68,301.45. Five percent of that equals 3,415.07 before costs. That is a what-if calculation. I would randomize a setup check-in, measure 90-day churn and compare incremental margin before scaling.”
