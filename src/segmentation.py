import pandas as pd


def segment(d):
    return d.assign(
        tenure_band=pd.cut(d.tenure, [-1, 12, 24, 48, float("inf")],
                           labels=["0-12", "13-24", "25-48", "49+"]),
        charge_band=pd.cut(d.monthly_charges, [0, 35, 70, 90, float("inf")],
                           right=False, labels=["<35", "35-<70", "70-<90", "90+"]),
        service_mix=d.internet_service + " / Support: " + d.tech_support,
        churn_flag=d.churn.eq("Yes").astype(int),
    )
