# Validation and publication review

## Reconciliation

The source is the supplied IBM fictional sample. [Snapshot audit](audit.md) contains its hash. The Power BI column below is the expected result under the documented DAX rules. No native report was supplied for comparison.

| Metric | Python | PostgreSQL | Power BI expectation | Tableau Desktop |
|---|---:|---:|---:|---:|
| Customers | 7,043 | 7,043 | 7,043 | 7,043 |
| Churned | 1,869 | 1,869 | 1,869 | 1,869 |
| Churn | 26.54% | 26.54% | 26.54% | 26.54% |
| Monthly exposure | 139,130.85 | 139,130.85 | 139,130.85 | 139,130.85 |
| Monthly contract churn | 42.71% | 42.71% | 42.71% | 42.71% |
| First-year monthly exposure | 68,301.45 | 68,301.45 | 68,301.45 | 68,301.45 |

All displayed rates use two decimals. Missing lifetime totals do not affect monthly charge sums. The full customer export has 7,043 unique IDs. The Hyper builder compared all 415 rows to the grouped frame. Its grouped CSV and Hyper use the same data. The XML uses relative paths and no credentials. No independent second computer was tested.

## Desktop evidence

Tableau Public 2025.2 opened the packaged workbook. All 19 worksheets were visible across four dashboard tabs. Initial XML and connection errors were resolved by ordering actions before sheets, targeting dashboards and placing the CSV under a federated connection. The final run showed the following results without those errors.

- Selecting Month-to-month returned 3,875 customers, 1,655 churned and 120,847.10 exposure. A second click restored 7,043.
- Selecting Electronic check produced 63.10% churn in the first-year monthly cell (602/954).
- Selecting 0–12 months showed electronic check exposure of 43,959.95.
- Selecting the first-year monthly group produced 1,994 accounts, 68,301.45 exposure and a hypothetical 3,415.07 at 5%. Nine unselected groups fail the priority rule on the default view. Their nulls are intentional.

The Tableau captures and [portfolio PDF](project-portfolio.pdf) show the observed pages. The GIF cycles through real states with no simulated interactions. A [recording script](../docs/dashboard_walkthrough.md) substitutes for video. No Power BI report, model or Power Query definition was in this project. Zero Power BI pages or screenshots were available. The original DAX and build plan are preserved. Native export and live DAX validation require a Desktop build.

## Release gates

The Tableau overview and contract filter were verified while signed out on 16 December 2026. The workbook contains 76 singleton groups, even though IDs were removed. Review license terms and small-cell disclosure before releasing any derived assets. See the [GitHub checklist](../docs/portfolio_guide.md). Never publish the full source archive, customer data, credentials or private learning files.

## Automated checks and file audit

- Ordinary pytest ran 17 passing checks and skipped the PostgreSQL integration case. The disposable PostgreSQL 18 run executed every SQL file and all 18 tests passed with zero failures or skips.
- Tests checked raw and processed IDs, churn and monthly charges, malformed fixtures, aggregation and filtered denominators, export schema, package members, sheet references, local Markdown links, screenshot integrity, GIF frame count, PDF rendering and Git protections. Hyper row equality was checked during the build. Application behavior was checked separately in Desktop.
- All seven PDF pages were rendered and visually reviewed. The five JPEGs are genuine Tableau captures. Only the viewport is cropped for derived previews. Small chart labels are clearest at full size.
- No broken local Markdown file targets. Both READMEs link to Tableau Public. No personal Windows paths were found in candidate text files or the workbook definition. The largest Git candidate was the portfolio PDF at about 1.13 MB. No oversized candidate files were found.
- The private learning probe matched the permanent ignore rule and Git listed no tracked learning files. No credentials, full datasets or individual customer identifiers were added to the workbook.
