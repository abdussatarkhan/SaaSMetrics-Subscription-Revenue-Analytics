-- Star Schema for B2B SaaS Metrics
CREATE TABLE dim_account (
    account_id VARCHAR(32) PRIMARY KEY,
    account_name VARCHAR(100),
    segment VARCHAR(30), -- Enterprise, Strategic, Mid-Market
    contract_start_date DATE
);

CREATE TABLE fact_mrr_snapshots (
    snapshot_id VARCHAR(64) PRIMARY KEY,
    snapshot_date DATE,
    account_id VARCHAR(32) REFERENCES dim_account(account_id),
    starting_mrr NUMERIC(12, 2),
    new_mrr NUMERIC(12, 2),
    expansion_mrr NUMERIC(12, 2),
    contraction_mrr NUMERIC(12, 2),
    churn_mrr NUMERIC(12, 2),
    ending_mrr NUMERIC(12, 2)
);
