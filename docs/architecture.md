# Data flow

The local archive is the source of truth. Python extracts and hashes the CSV, checks the schema, normalizes values and validates customer grain before either branch runs.

- The reporting branch derives segments, calculates aggregate evidence and writes a customer CSV for Power BI. The notebook reads those outputs.
- The database branch independently reloads cleaned fields using COPY. A single transaction creates the objects, replaces the dedicated snapshot, compares count, churn and exposure with Python, then runs the SQL files. An exception rolls back the transaction.
- The primary key prevents duplicate customers. The compound index supports contract and tenure filters. Full scans are reasonable for a small snapshot. The metrics view derives bands and proxies without extra stored fields.

A single customer snapshot avoids artificial joins across one-to-one attributes. A separate event fact would require dated records. SQL and Python implement matching bands, checked on a synthetic fixture.
