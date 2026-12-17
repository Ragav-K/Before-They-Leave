# Interview walkthrough

## Give a 30-second summary

“I used IBM’s fictional telco snapshot to decide which retention pilot to run first. I validated 7,043 accounts, reproduced the main totals in PostgreSQL and prepared a Power BI reporting model. First-year monthly contracts accounted for about half of monthly charge exposure. I would test onboarding there and measure incremental retention against a control group.”

## Questions to rehearse

**Why this dataset?** It contains churn labels, plan attributes and charges at the same grain. That supports interpretable segment comparisons without inventing billing events.

**What was tricky about cleaning?** Standard missing-value counts missed whitespace. I stripped strings, kept 11 blank totals as nulls and checked their tenure. I rejected duplicate or malformed IDs and inconsistent service labels. A customer without internet is ineligible for internet support and belongs in a separate category.

**Why one table?** Each customer appears once. The ID primary key enforces that grain. COPY loads a validated snapshot transactionally. The metrics view derives churn flags, exposure and bands. Splitting attributes into one-to-one tables adds joins without history.

**Explain the SQL in order.** The exploration query checks row counts, missing totals and charge sums. The lateral VALUES list turns attributes into comparable groups, so never sum across attributes. GROUPING SETS computes contract, tenure and joint totals. The priority CTE uses HAVING for size, joins a portfolio benchmark and applies DENSE_RANK to exposure. Equal amounts share a rank.

**Why these segments?** Tenure bands distinguish onboarding from established accounts. Rounded charge quartiles give similarly sized comparisons. Within fiber, separate support customers from eligible customers without support. These cuts are descriptive and can be varied to test sensitivity.

**Calculate a KPI aloud.** Divide 1,024 by 1,994 for 51.35% churn in first-year monthly contracts. Sum monthly charges only for the 1,024 labeled Yes to get 68,301.45. Applying 5% gives 3,415.07 hypothetical monthly charge units before costs. No transaction history establishes a realized loss.

**What does the statistical test add?** Wilson gives an illustrative range for a binary proportion. Pearson compares observed contract counts with independence expectations. The smallest expected cell is 390.9. Cramér’s V of 0.410 summarizes association strength. It does not say 41% of churn is caused by contract. Unique IDs cannot guarantee independent sampling.

**How does DAX respond to filters?** COUNTROWS counts visible customers, SUM adds the binary flag and DIVIDE handles empty denominators. CALCULATE restricts exposure to churned rows. REMOVEFILTERS keeps the portfolio benchmark fixed. A disconnected scenario selection scales exposure without changing counts. Verify a selected cell against Priorities.csv before presenting.

**How would you debug a mismatch?** Check file freshness, the selected slicers, decimal parsing and row grain. Compare the unfiltered SQL check with the audit, then inspect a single contract and tenure cell. Run pytest and the temporary database check.

**Would you recommend longer contracts for everyone?** No. Plan selection and tenure can confound the observed gap. Test onboarding first, track 90-day churn and compare incremental margin after costs. A prospective pilot needs new data. Describe the Desktop report as planned until built and verified.

## Sixty-second project explanation

“I wanted to distinguish groups with high churn rates from groups with high monthly charge exposure. I cleaned 7,043 fictional IBM Telco accounts with pandas and validated the same snapshot in PostgreSQL. The overall churn rate was 26.54%. Monthly contracts in their first year had 51.35% churn and accounted for almost half of all exposure. I built four Tableau dashboards with filter actions so an analyst can investigate individual groups. I used grouped counts to protect IDs while retaining correct denominators. I also wrote a Power BI model plan and DAX measures. My recommendation is to test a check-in for new monthly accounts. A controlled trial would establish whether retention improves enough to cover the cost.”

**What differed between the BI tools?** Power BI was designed for one customer per row. Its Power Query plan sets data types after Python preprocessing. The Tableau extract contains 415 combinations, so the workbook sums counts and divides totals. I checked every Hyper row against pandas and tested four actions in Desktop. The original Power BI design still requires implementation. An early Tableau action changed the numbers but produced an internal connection error. Moving the CSV into a named federated connection resolved the error on retest.

**What would you improve?** Add a user-adjustable scenario, investigate small-cell suppression before public sharing and compare the same filters against live DAX once a native report exists.

See the [two-minute walkthrough](dashboard_walkthrough.md) and [resume bullets](portfolio_guide.md).
