# Rebuild the portfolio

Start in the repository root with the supplied archive.zip and Python 3.11. Keep the five original Tableau screenshots for the PDF. Install PostgreSQL 18 locally if using the disposable SQL test.

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt -r requirements-portfolio.txt
$env:Path="$PWD\.venv\Scripts;C:\Program Files\PostgreSQL\18\bin;$env:Path"
python -m src.export_powerbi
python scripts/build_tableau.py
python scripts/create_portfolio.py
python -m pytest -q
python scripts/check_db.py
git check-ignore -v my-learning/probe
git ls-files -- my-learning
git status --short -uall
```

The builder regenerates the grouped CSV, checks every row in Hyper and packages both with the XML. It replaces the generated workbook. Save any manual edits separately. Run the PDF script only with the matching sample and captures. Its narrative and benchmark use this snapshot. It renders the cover, overview crop, seven PDF pages and a five-frame GIF from presentation captures. Screenshots require a manual Desktop session. Recapture after changing workbook visuals or data.

For repeatable capture use Tableau Public 2025.2 presentation mode at 1536 by 864. Open each page unfiltered, move the pointer outside the chart and wait for tooltips to close. Save the window in the existing numbered JPEG filenames. Capture the monthly selection as image 05. Adjust the crop in create_portfolio.py if the viewport changes. Inspect all seven review PNGs under .tableau-temp.

## GitHub readiness

- Review README, code, SQL, synthetic fixture, notebook, documentation and tests. Review the sample license before sharing aggregate outputs, screenshots, GIF, PDF or workbook. Source distribution terms were absent from the ZIP.
- Git ignores raw and processed records, credentials, the private learning directory, databases and caches, local Power BI projects and Tableau packages. Review for secrets and check staged paths. Keep the private rule permanently.
- Both READMEs link to Tableau Public. Rebuild the package locally using the commands above.
- This repository started on main with no commits or remote. Publication, repository creation and remote changes require separate approval. Use [validation results](../reports/validation_report.md) for the file audit.

## Application materials

**GitHub description**  
Customer churn and monthly charge exposure analysis for 7,043 fictional telco accounts with PostgreSQL, Python, Tableau Hyper and a Power BI reporting plan.

**Topics**  
customer-churn, data-analysis, tableau-public, postgresql, pandas, data-visualization, dax, pytest

**Resume bullets**

- Validated 7,043 IBM Telco sample accounts in Python, retaining 11 unknown billing totals and enforcing unique customer IDs.
- Built PostgreSQL views and ranking queries to compare churn and monthly charge exposure across 12 contract and tenure groups.
- Created 19 Tableau worksheets and four interactive dashboards from 415 grouped Hyper records, reconciling KPIs against Python and SQL.
- Identified a first-year monthly-contract segment with 51.35% churn and proposed a controlled onboarding pilot.

**LinkedIn project description**  
I explored where a fictional telecom company could start testing retention offers. I used Python to clean account records, PostgreSQL to rank segments and Tableau Public Desktop to compare churn with monthly charge exposure. Monthly customers in their first year represented almost half of the exposure. I proposed measuring 90-day churn against usual onboarding before scaling an offer. The project includes a reproducible workbook builder and a Power BI design with DAX measures.

See the [Tableau description](../tableau/publishing_guide.md).
