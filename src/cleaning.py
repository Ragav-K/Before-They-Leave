import pandas as pd
from .config import FIELDS, ADDONS
from .validation import validate

YES_NO = ["Yes", "No"]
CATEGORIES = {
    "gender": ["Female", "Male"],
    "senior_citizen": ["0", "1"],
    "multiple_lines": YES_NO + ["No phone service"],
    "internet_service": ["DSL", "Fiber optic", "No"],
    "contract": ["Month-to-month", "One year", "Two year"],
    "payment_method": ["Electronic check", "Mailed check", "Bank transfer (automatic)",
                       "Credit card (automatic)"],
    **{c: YES_NO + ["No internet service"] for c in ADDONS},
    **{c: YES_NO for c in ["partner", "dependents", "phone_service", "paperless_billing", "churn"]},
}


def clean(raw):
    names = {c.replace("_", ""): c for c in FIELDS}
    d = raw.rename(columns=lambda c: names[c.strip().lower().replace("_", "")])
    if sorted(d.columns) != sorted(FIELDS) or d.empty:
        raise ValueError("Unexpected schema or empty snapshot")
    d = d[FIELDS].astype("string").apply(lambda x: x.str.strip()).replace("", pd.NA)
    for col, options in CATEGORIES.items():
        lookup = {s.lower(): s for s in options}
        d[col] = d[col].str.lower().map(lookup)
        if d[col].isna().any():
            raise ValueError(col)
    for col in ["tenure", "monthly_charges", "total_charges"]:
        d[col] = pd.to_numeric(d[col], errors="raise")
    validate(d)
    return d.astype({"tenure": int, "senior_citizen": int})
