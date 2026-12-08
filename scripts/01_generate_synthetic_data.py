"""SaaSMetrics B2B Subscription Revenue Synthetic Data Generator."""

import argparse
import os
import numpy as np
import pandas as pd


def generate_dataset(
    n_accounts: int = 300,
    n_snapshots: int = 3600,
    output_dir: str = "data",
    seed: int = 42,
) -> tuple[pd.DataFrame, pd.DataFrame]:
    """Generate synthetic B2B SaaS account dimension and MRR snapshot fact CSVs."""
    os.makedirs(output_dir, exist_ok=True)
    rng = np.random.default_rng(seed)

    df_acc = pd.DataFrame(
        {
            "account_id": [f"ACC_{i:04d}" for i in range(1, n_accounts + 1)],
            "account_name": [f"Enterprise Client {i}" for i in range(1, n_accounts + 1)],
            "segment": rng.choice(["Enterprise", "Strategic", "Mid-Market"], n_accounts, p=[0.2, 0.3, 0.5]),
        }
    )
    df_acc.to_csv(os.path.join(output_dir, "dim_account.csv"), index=False)

    starting = np.round(rng.exponential(scale=3500, size=n_snapshots) + 500, 2)
    expansion = np.round(rng.uniform(0, 800, size=n_snapshots), 2)
    churn = np.round(rng.choice([0, 1500], size=n_snapshots, p=[0.96, 0.04]), 2)

    df_snaps = pd.DataFrame(
        {
            "snapshot_id": [f"SNAP_{i:06d}" for i in range(1, n_snapshots + 1)],
            "account_id": rng.choice(df_acc["account_id"], n_snapshots),
            "starting_mrr": starting,
            "expansion_mrr": expansion,
            "churn_mrr": churn,
            "ending_mrr": np.round(starting + expansion - churn, 2),
        }
    )
    df_snaps.to_csv(os.path.join(output_dir, "fact_mrr_snapshots.csv"), index=False)
    print(f"SaaS MRR snapshots generated in {output_dir}/")
    return df_acc, df_snaps


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="SaaSMetrics Synthetic Data Generator")
    parser.add_argument("--accounts", type=int, default=300)
    parser.add_argument("--records", type=int, default=3600)
    parser.add_argument("--out", type=str, default="data")
    args = parser.parse_args()
    generate_dataset(n_accounts=args.accounts, n_snapshots=args.records, output_dir=args.out)
