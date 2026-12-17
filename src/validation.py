import numpy as np
from .config import ADDONS


def validate(d):
    ids = d.customer_id
    if not ids.is_unique or not ids.str.fullmatch(r"[0-9]{4}-[A-Z]{5}").fillna(False).all():
        raise ValueError("Invalid or duplicate customer ID")
    if d.drop(columns="total_charges").isna().any().any():
        raise ValueError("Required field missing")
    for col in ["monthly_charges", "total_charges", "tenure"]:
        x = d[col].dropna()
        if not np.isfinite(x).all() or (x < 0).any():
            raise ValueError(col)
        if col == "tenure" and (x % 1 != 0).any():
            raise ValueError(col)
        if col != "tenure" and not np.allclose(x, x.round(2), rtol=0, atol=1e-9):
            raise ValueError(col)
    for col in ADDONS:
        if not d[col].eq("No internet service").equals(d.internet_service.eq("No")):
            raise ValueError(col)
    if not d.multiple_lines.eq("No phone service").equals(d.phone_service.eq("No")):
        raise ValueError("multiple_lines")
