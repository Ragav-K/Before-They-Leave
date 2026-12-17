import psycopg
from dotenv import load_dotenv
from .config import ROOT, FIELDS


def load(conn, d):
    with conn.cursor() as cur:
        for file in ["schema", "indexes", "views"]:
            cur.execute((ROOT / f"database/{file}.sql").read_text())
        cur.execute("TRUNCATE telco.customer")
        with cur.copy("COPY telco.customer FROM STDIN WITH (FORMAT CSV)") as copy:
            copy.write(d[FIELDS].to_csv(index=False, header=False))
        cur.execute("SELECT count(*), sum(churn_flag), sum(exposure) FROM telco.metrics")
        n, churn, proxy = cur.fetchone()
        yes = d.churn.eq("Yes")
        if (n, churn, float(proxy)) != (len(d), yes.sum(), round(d.loc[yes, "monthly_charges"].sum(), 2)):
            raise ValueError("Snapshot reconciliation failed")
        print("Reconciled", n, churn, proxy)


if __name__ == "__main__":
    from .ingestion import read_archive
    from .cleaning import clean
    load_dotenv(ROOT / ".env")
    with psycopg.connect("") as conn:
        load(conn, clean(read_archive()[0]))
        for path in sorted((ROOT / "sql").glob("*/*.sql")):
            print(path.name)
            for row in conn.execute(path.read_text()):
                print(*row)
