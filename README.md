# Before They Leave — Customer Churn & Revenue Risk Analytics

A customer-level analysis of where churn and monthly charge exposure overlap in IBM’s fictional telco sample.

**[Live Tableau dashboard](https://public.tableau.com/app/profile/ragav.k/viz/BeforeTheyLeave-CustomerChurnandMonthlyChargeExposure/01Executiveoverview)** · [Portfolio PDF](reports/project-portfolio.pdf) · [Dashboard gallery](#dashboard-gallery) · [Reproduce](docs/portfolio_guide.md) · [Validation](reports/validation_report.md)

**Python · pandas · SciPy · PostgreSQL · Tableau Public Desktop · Hyper API · Power BI design and DAX · pytest**

## Where should a retention team start?

**Test onboarding for month-to-month customers in their first year.** This group accounts for 1,994 of 7,043 customers but 68,301.45 of 139,130.85 in monthly charges associated with churn. Its churn rate is 51.35%, nearly double the portfolio rate.

[![Tableau executive overview showing customer counts, exposure and churn comparisons](assets/overview.png)](reports/project-portfolio.pdf)

## Dashboard gallery

[Explore the interactive Tableau dashboard](https://public.tableau.com/app/profile/ragav.k/viz/BeforeTheyLeave-CustomerChurnandMonthlyChargeExposure/01Executiveoverview) · [Watch the filtered views](assets/dashboard-demo.gif) · [Explore the calculations](tableau/README.md)

Select a bar in the chart marked **Select** to filter the other charts on its page. Click it again to reset. The four dashboard tabs were tested in Tableau Public Desktop 2025.2. The executive overview and contract filter were verified while signed out on 16 December 2026.

| Dashboard | Decision | Preview |
|---|---|---|
| Executive overview | Which contract accounts for most exposure? | [All customers](tableau/screenshots/01-overview.jpg) · [Monthly only](tableau/screenshots/05-monthly.jpg) |
| Churn comparisons | How do service and payment groups differ? | [Compare rates](tableau/screenshots/02-comparisons.jpg) |
| Monthly exposure | Which charge bands account for the biggest amounts? | [Compare amounts](tableau/screenshots/03-exposure.jpg) |
| Retention opportunities | Which groups merit an experiment? | [Review the 5% scenario](tableau/screenshots/04-retention.jpg) |

The Tableau workbook uses 415 grouped records. Summing churned counts and dividing by summed customer counts preserves the denominator as selections change. The 5% scenario is hypothetical and excludes intervention costs.

## Findings

| Snapshot metric | Result |
|---|---:|
| Customers labeled as churned | 1,869 |
| Churn rate | 26.54% |
| Monthly charge proxy across all customers | 456,116.60 |
| Churned share of monthly charges | 30.50% |
| Mean charge for churned / retained customers | 74.44 / 61.27 |

The goal is to identify concentrations of churn, compare segments on a consistent denominator and prioritize retention experiments. A segment with the highest churn rate can differ from the one with the largest exposure.

![Monthly charge bands compared by churn rate and exposure](reports/bands.png)

The 70 to under 90 band leads on churn rate while 90+ leads on exposure. Month-to-month churn is 42.71%, compared with 11.27% on one-year contracts and 2.83% on two-year contracts. Electronic check customers show 45.29% churn. Within fiber plans, the rate is 49.37% without tech support and 22.63% with it. Test support outreach and investigate billing clarity before offering incentives.

Read the [findings](reports/findings.md), [experiment proposals](reports/recommendations.md) and [limitations](reports/limitations.md).

## Source and method

The user-supplied IBM Telco Customer Churn sample comes from WA_Fn-UseC_-Telco-Customer-Churn.csv in archive.zip. It represents a fictional company. The original distribution URL and license were not supplied. Full data stays local. All 7,043 rows have distinct customer IDs across 21 source fields. Eleven blank TotalCharges values occur at zero tenure. They remain null and those customers remain in the denominator.

Churn rate divides churned customers by all customers in scope. Exposure sums monthly charges on churned records. This snapshot cannot establish realized losses, missed payments, trends or causal effects.

The 95% Wilson interval is 25.52%–27.58%. Pearson’s contract-by-churn test gives χ²(2) = 1,184.60, p < 0.001 and Cramér’s V = 0.410. The contract differences are large enough to investigate, but selection into plans could explain them. The [audit](reports/audit.md) records expected counts and the file hash. Statistical inference is illustrative for this fictional sample.

## Architecture and repository

```mermaid
flowchart LR
  ZIP[Local IBM archive] --> PY[Python cleaning and validation]
  PY --> PG[PostgreSQL snapshot]
  PG --> SQL[Views and segment ranking]
  PY --> CSV[Segmented customer export]
  CSV --> G[415 groups] --> H[Hyper extract] --> T[Four Tableau dashboards]
  CSV --> BI[Power BI Desktop build]
  CSV --> NB[Jupyter analysis]
```

| Path | Purpose |
|---|---|
| data/ | Local raw and processed data plus a synthetic test fixture |
| src/ | Pandas, NumPy, SciPy and psycopg pipeline |
| database/ and sql/ | Schema, indexes, view, reconciliation, comparisons, exposure and ranking |
| scripts/ and tests/ | Temporary PostgreSQL validation and pytest suite |
| notebooks/ and reports/ | [Jupyter and Matplotlib analysis](notebooks/analysis.ipynb), evidence and decisions |
| tableau/ and assets/ | Tableau guide, Desktop captures and animated walkthrough |
| powerbi/ | DAX, model, page specifications and manual build |
| docs/ | [Setup](docs/setup.md), [architecture](docs/architecture.md), [dictionary](docs/data_dictionary.md) and [interview guide](docs/interview_guide.md) |

## Run locally

Place the supplied archive.zip at the root. Use Python 3.11 and PowerShell.

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
$env:Path="$PWD\.venv\Scripts;C:\Program Files\PostgreSQL\18\bin;$env:Path"
python -m src.export_powerbi
python -m pytest -q
python scripts/check_db.py
python -m nbconvert --execute --inplace notebooks/analysis.ipynb
```

PostgreSQL 18 was tested. The disposable check loads the snapshot, runs all SQL analyses and includes the integration test. For a persistent database follow [setup](docs/setup.md), configure .env and run `python -m src.database`. This refresh replaces the dedicated telco.customer snapshot.

Start with [validation](sql/exploration/check.sql), compare [customer segments](sql/churn_analysis/comparisons.sql), inspect [exposure shares](sql/revenue_analysis/exposure.sql) and [rank priorities](sql/advanced/priorities.sql). The ranking keeps groups of at least 100 above the portfolio rate and orders them by exposure.

## Power BI

Follow the [build guide](powerbi/build_guide.md) for Executive Overview, Churn Drivers & Segments, Revenue at Risk and Retention Opportunities. A disconnected scenario table allows hypothetical changes to exposure. The [DAX measures](powerbi/measures.dax) count customer rows, divide churned counts by visible accounts and sum monthly charges for churned accounts. Data preparation runs in Python. The intended Power Query steps set column types and preserve null totals. The native report, Power Query execution and DAX results remain unverified. The dashboard captures above come from Tableau.

Use the [portfolio instructions](docs/portfolio_guide.md) for optional dependencies, package generation, PDF rendering and tests.

## Publishing and next steps

Before publishing, review dataset redistribution rights, staged files and notebook outputs. Run `git check-ignore my-learning/probe` and confirm `git ls-files -- my-learning` returns nothing. Never publish that private directory, credentials or full datasets. After explicit approval, stage reviewed files, inspect `git diff --cached --stat`, commit locally, connect an empty GitHub repository as origin and use `git push -u origin main`.

Future work could compare support gaps within matched contract and tenure groups and collect dated pilot outcomes to estimate incremental retention.
