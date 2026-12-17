from .config import OUT, REPORT, ROOT
from .ingestion import read_archive
from .cleaning import clean
from .segmentation import segment
from .revenue_analysis import summarize
from .churn_analysis import analyze


def export(d, out=OUT):
    out.mkdir(exist_ok=True, parents=True)
    d.to_csv(out / "Customers.csv", index=False)
    groups = summarize(d, ["contract", "tenure_band"]).sort_values("exposure", ascending=False)
    groups.to_csv(out / "Priorities.csv", index=False, float_format="%.6f")


def main():
    raw, digest = read_archive()
    d = segment(clean(raw))
    groups, stats = analyze(d)
    export(d)
    groups.to_csv(REPORT / "segments.csv", index=False, float_format="%.6f")
    d.groupby("churn").monthly_charges.describe().to_csv(REPORT / "charges.csv")
    blank = d.total_charges.isna()
    quality = f"""# Snapshot audit

IBM Telco sample supplied in archive.zip. Extracted CSV SHA-256 is {digest}.

{len(raw)} rows, {len(raw.columns)} source columns, {raw.duplicated().sum()} duplicate rows,
{d.customer_id.nunique()} unique valid IDs. Tenure spans {d.tenure.min()} to {d.tenure.max()} months.
{blank.sum()} unknown totals, including {(blank & d.tenure.eq(0)).sum()} at zero tenure.
All required fields passed validation. Monthly charges span {d.monthly_charges.min()} to {d.monthly_charges.max()}.

{stats}
"""
    (REPORT / "audit.md").write_text(quality, encoding="utf8")
    print(quality)
    print(summarize(d, "churn"))
    print(groups.head(18).to_string(index=False))
    print(summarize(d, ["contract", "tenure_band"]).nlargest(3, "exposure"))


if __name__ == "__main__":
    main()
