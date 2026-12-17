# Local setup

Use PowerShell from the project root with Python 3.11 and the original archive.zip. The archive must contain the single supplied IBM CSV. See reports/audit.md for its extracted SHA-256. A clone needs a local copy of the same ZIP.

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
$env:Path="$PWD\.venv\Scripts;C:\Program Files\PostgreSQL\18\bin;$env:Path"
python -m src.export_powerbi
python -m pytest -q
python -m nbconvert --execute --inplace notebooks/analysis.ipynb
python scripts/check_db.py
```

Adjust the PostgreSQL bin path for your installation. The last command needs initdb and pg_ctl, a free loopback port 55483 and a nonadministrator account. It runs all SQL files and includes the database test skipped by ordinary pytest. Its temporary server uses a random password and is removed on exit. If a notebook kernel is missing, run `python -m ipykernel install --sys-prefix --name python3` in the environment.

## Persistent PostgreSQL option

Start your own PostgreSQL server and select a role with database creation rights. For a local server using the default port and postgres role, run once

```powershell
createdb -h localhost -U postgres before_they_leave
Copy-Item .env.example .env
```

Edit .env locally for your role, host, port and password. Existing PG environment variables take precedence. Check the target carefully. Each run **replaces all rows in telco.customer** inside a transaction. Use a dedicated database. Run

```powershell
python -m src.database
psql -h localhost -U postgres -d before_they_leave -f sql/exploration/check.sql
```

Expect 7,043 IDs, 11 missing totals, zero missing totals beyond month zero and 1,869 churn labels. The Python reporting branch works independently. Open powerbi/build_guide.md to build the report.
