-- Supports contract-specific tenure ranges as snapshots grow.
CREATE INDEX IF NOT EXISTS customer_contract_tenure ON telco.customer(contract, tenure);
