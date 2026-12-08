"""Automated tests for SaaSMetrics B2B Subscription Revenue pipeline & KPIs."""

import importlib.util
import os
import pandas as pd


def _load_generator():
    script_path = os.path.join(os.path.dirname(__file__), "..", "scripts", "01_generate_synthetic_data.py")
    spec = importlib.util.spec_from_file_location("saas_gen", script_path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def test_saas_data(tmp_path):
    mod = _load_generator()
    mod.generate_dataset(n_accounts=30, n_snapshots=240, output_dir=str(tmp_path))

    acc_csv = tmp_path / "dim_account.csv"
    snaps_csv = tmp_path / "fact_mrr_snapshots.csv"
    assert acc_csv.is_file()
    assert snaps_csv.is_file()

    accounts = pd.read_csv(acc_csv)
    snaps = pd.read_csv(snaps_csv)
    assert len(accounts) == 30
    assert len(snaps) == 240
    assert set(snaps["account_id"]).issubset(set(accounts["account_id"]))
    recomputed = (snaps["starting_mrr"] + snaps["expansion_mrr"] - snaps["churn_mrr"]).round(2)
    assert (snaps["ending_mrr"] == recomputed).all()
    assert snaps["ending_mrr"].sum() > 0
