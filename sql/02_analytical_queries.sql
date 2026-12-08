-- SaaSMetrics Net Dollar Retention (NRR) & MRR Bridge Queries

-- 1. Net Dollar Retention & Gross Retention by Customer Segment
SELECT
    a.segment,
    COUNT(DISTINCT s.account_id) AS accounts_count,
    ROUND(SUM(s.starting_mrr), 2) AS starting_mrr,
    ROUND(SUM(s.expansion_mrr), 2) AS expansion_mrr,
    ROUND(SUM(s.churn_mrr), 2) AS churn_mrr,
    ROUND(SUM(s.ending_mrr), 2) AS ending_mrr,
    ROUND(
        (SUM(s.starting_mrr) + SUM(s.expansion_mrr) - SUM(s.churn_mrr))
        / NULLIF(SUM(s.starting_mrr), 0) * 100,
        2
    ) AS net_dollar_retention_pct
FROM fact_mrr_snapshots s
JOIN dim_account a ON s.account_id = a.account_id
GROUP BY a.segment
ORDER BY ending_mrr DESC;

-- 2. Monthly MRR Waterfall & Cohort Velocity
SELECT
    DATE_TRUNC('month', snapshot_date) AS billing_month,
    ROUND(SUM(new_mrr), 2) AS new_mrr,
    ROUND(SUM(expansion_mrr), 2) AS expansion_mrr,
    ROUND(SUM(contraction_mrr), 2) AS contraction_mrr,
    ROUND(SUM(churn_mrr), 2) AS churn_mrr,
    ROUND(SUM(ending_mrr), 2) AS ending_mrr
FROM fact_mrr_snapshots
GROUP BY DATE_TRUNC('month', snapshot_date)
ORDER BY billing_month;
