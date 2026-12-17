import pandas as pd
import numpy as np
from scipy.stats import chi2_contingency, binomtest
from .revenue_analysis import summarize
from .config import ADDONS


def analyze(d):
    frames = []
    for key in ["contract", "tenure_band", "charge_band", "payment_method", "internet_service",
                "gender", "senior_citizen", "service_mix", *ADDONS]:
        g = summarize(d, key).rename(columns={key: "segment"})
        g["attribute"] = key
        frames.append(g)
    groups = pd.concat(frames, ignore_index=True)
    table = pd.crosstab(d.contract, d.churn)
    chi, p, df, expected = chi2_contingency(table, correction=False)
    if expected.min() < 5:
        raise ValueError("Sparse contract table")
    n = len(d)
    ci = binomtest(int(d.churn_flag.sum()), n).proportion_ci(method="wilson")
    stats = (f"Churn {d.churn_flag.mean():.2%}, Wilson 95% interval {ci.low:.2%} to {ci.high:.2%}. "
             f"Contract by churn chi-square({df}) = {chi:.2f}, p = {p:.3g}, "
             f"minimum expected count {expected.min():.1f}, Cramer's V = {np.sqrt(chi/n):.3f}.")
    return groups, stats
