def summarize(d, keys):
    return (d.assign(exposure=d.monthly_charges.where(d.churn_flag.eq(1), 0))
            .groupby(keys, observed=True)
            .agg(customers=("customer_id", "size"), churned=("churn_flag", "sum"),
                 rate=("churn_flag", "mean"), mean_charge=("monthly_charges", "mean"),
                 charge_proxy=("monthly_charges", "sum"), exposure=("exposure", "sum"))
            .reset_index())
