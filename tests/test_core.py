import os
import pandas as pd
import pytest
from src.cleaning import clean
from src.segmentation import segment
from src.revenue_analysis import summarize
from src.export_powerbi import export


@pytest.fixture
def raw():
    return pd.read_csv("data/samples/fixture.csv", dtype=str, keep_default_na=False)


def test_clean(raw):
    d = clean(raw)
    assert d.total_charges.isna().sum() == 1
    assert d.churn.tolist() == ["Yes", "No", "No", "Yes"]
    assert d.tenure.iloc[0] == 0


@pytest.mark.parametrize("column,value", [
    ("customer_id", "0002-BBBBB"), ("customer_id", ""), ("monthly_charges", "-1"),
    ("total_charges", "bad"), ("tenure", "1.5"), ("churn", "maybe"),
    ("monthly_charges", ""), ("total_charges", "-1"), ("tech_support", "No internet service")
])
def test_invalid(raw, column, value):
    raw.loc[0, column] = value
    with pytest.raises(ValueError):
        clean(raw)


def test_bands(raw):
    d = segment(clean(raw))
    assert list(d.tenure_band) == ["0-12", "13-24", "25-48", "49+"]
    assert list(d.charge_band) == ["<35", "35-<70", "70-<90", "90+"]


def test_metrics(raw):
    row = summarize(segment(clean(raw)), "contract").iloc[0]
    assert row.rate == .5
    assert row.exposure == 110
    assert row.charge_proxy == 215


def test_export(raw, tmp_path):
    export(segment(clean(raw)), tmp_path)
    assert pd.read_csv(tmp_path / "Customers.csv").customer_id.nunique() == 4
    assert pd.read_csv(tmp_path / "Priorities.csv").exposure.sum() == 110


@pytest.mark.skipif(os.getenv("TEST_DB") != "1", reason="Run scripts/check_db.py")
def test_postgres(raw):
    import psycopg
    from src.database import load
    with psycopg.connect("") as conn:
        load(conn, clean(raw))
        rows = conn.execute("SELECT tenure_band,charge_band FROM telco.metrics ORDER BY tenure").fetchall()
        d = segment(clean(raw))
        assert rows == list(zip(d.tenure_band, d.charge_band))
        conn.rollback()
