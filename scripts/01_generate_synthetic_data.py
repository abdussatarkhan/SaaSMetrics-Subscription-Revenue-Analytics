import pandas as pd
import numpy as np
import os

os.makedirs('data', exist_ok=True)
np.random.seed(42)

n_acc = 300
accounts = {
    'account_id': [f'ACC_{i:04d}' for i in range(1, n_acc + 1)],
    'account_name': [f'Enterprise Client {i}' for i in range(1, n_acc + 1)],
    'segment': np.random.choice(['Enterprise', 'Strategic', 'Mid-Market'], n_acc, p=[0.2, 0.3, 0.5])
}
pd.DataFrame(accounts).to_csv('data/dim_account.csv', index=False)

n_snaps = 3600
snaps = {
    'snapshot_id': [f'SNAP_{i:06d}' for i in range(1, n_snaps + 1)],
    'account_id': np.random.choice(accounts['account_id'], n_snaps),
    'starting_mrr': np.round(np.random.exponential(scale=3500, size=n_snaps) + 500, 2),
    'expansion_mrr': np.round(np.random.uniform(0, 800, size=n_snaps), 2),
    'churn_mrr': np.round(np.random.choice([0, 1500], size=n_snaps, p=[0.96, 0.04]), 2)
}
df_s = pd.DataFrame(snaps)
df_s['ending_mrr'] = df_s['starting_mrr'] + df_s['expansion_mrr'] - df_s['churn_mrr']
df_s.to_csv('data/fact_mrr_snapshots.csv', index=False)
print("SaaS MRR snapshots generated in data/")
