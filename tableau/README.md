# Before They Leave in Tableau Public

Open [the live dashboard](https://public.tableau.com/app/profile/ragav.k/viz/BeforeTheyLeave-CustomerChurnandMonthlyChargeExposure/01Executiveoverview). The packaged workbook stays outside Git. A fresh checkout can generate it from the supplied archive using the [reproduction guide](../docs/portfolio_guide.md). Press F7 for presentation mode. Use the first four tabs to navigate. Select a bar in the chart marked “Select” to filter other charts on the same dashboard. Click the same mark again to reset. Hover for details.

| Tab | Source selection | What to look for |
|---|---|---|
| [Overview](screenshots/01-overview.jpg) | Contract | Monthly contracts account for 120,847.10 of exposure. See [filtered view](screenshots/05-monthly.jpg). |
| [Churn](screenshots/02-comparisons.jpg) | Payment | Compare support within internet type and inspect plan mix by tenure. |
| [Exposure](screenshots/03-exposure.jpg) | Tenure | Compare payment and price groups within the same tenure band. |
| [Retention](screenshots/04-retention.jpg) | Contract and tenure | Compare the size of each candidate audience with a hypothetical 5% scenario. |

## Data model

The [builder](../scripts/build_tableau.py) reads Customers.csv after the existing Python cleaning pipeline. It validates unique IDs and matching flags, calculates exposure per account, then groups once on contract, tenure band, payment, service mix and price band. The portable package contains a CSV and matching Hyper extract of the same 415 groups. Tableau uses the extract. Never append these two tables. “Auto card” and “Auto bank” abbreviate automatic payments. “Help” means tech support. Numeric price prefixes control sorting. Neither ID nor total charges enter the package. Small cells remain possible, including 76 with one fictional account.

## Calculations and differences from Power BI

- Customers and churned are sums of counts. Counting extract rows would count groups.
- Rate uses `SUM([Churned])/SUM([Customers])`. Mean uses `SUM([Charges])/SUM([Customers])`. Each populated group has a positive denominator.
- Exposure sums charges only where the churn label was Yes. Priority returns that sum when customer count reaches 100 and Rate exceeds 1869/7043. Nine null marks on page four represent groups outside the screen. The fixed baseline is specific to this sample.
- Pilot uses `SUM([Exposure])*0.05`. The Power BI plan offers a variable scenario. Tableau fixes 5% and uses page-specific selection actions instead of synced slicers. It shows exposure amounts and group comparisons without a separate selected-share measure.
- All charges use original units. There is no calendar, transaction ledger, geography or verified intervention effect.

See [validation](../reports/validation_report.md) and [publishing guidance](publishing_guide.md).
