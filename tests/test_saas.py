import os
import pandas as pd

def test_saas_data():
    assert os.path.exists('data/fact_mrr_snapshots.csv')
    df = pd.read_csv('data/fact_mrr_snapshots.csv')
    assert len(df) > 0
    assert df['ending_mrr'].sum() > 0
