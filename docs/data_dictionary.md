# SaaSMetrics Data Dictionary

## Dimension Table

- `dim_account`: Customer accounts (`account_id`, `account_name`, `segment`, `contract_start_date`).

## Fact Table

- `fact_mrr_snapshots`: Monthly recurring revenue waterfall (`snapshot_id`, `snapshot_date`, `account_id`, `starting_mrr`, `new_mrr`, `expansion_mrr`, `contraction_mrr`, `churn_mrr`, `ending_mrr`).
