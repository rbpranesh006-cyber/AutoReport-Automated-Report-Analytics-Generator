import pandas as pd
import pytest

from autoreport.ingestion.loader import load_data


def test_load_csv():
    df = load_data("data/sample_sales.csv")
    assert isinstance(df, pd.DataFrame)
    assert len(df) == 8


def test_load_excel():
    df = load_data("data/sample_sales.xlsx")
    assert isinstance(df, pd.DataFrame)
    assert len(df) == 8


def test_load_json():
    df = load_data("data/sample_sales.json")
    assert isinstance(df, pd.DataFrame)
    assert len(df) == 3


def test_load_sqlite():
    df = load_data("data/sample_sales.db", table_name="sales")
    assert isinstance(df, pd.DataFrame)
    assert len(df) == 8


def test_load_sqlite_without_table_name():
    with pytest.raises(ValueError, match="table_name is required"):
        load_data("data/sample_sales.db")


def test_load_unsupported_file():
    with pytest.raises(ValueError, match="Unsupported data source"):
        load_data("data/sample_sales.txt")
def test_load_rest_api(monkeypatch):
    expected_df = pd.DataFrame([
        {"name": "Laptop", "price": 45000}
    ])

    def fake_read_rest_api(url):
        return expected_df

    monkeypatch.setattr(
        "autoreport.ingestion.loader.read_rest_api",
        fake_read_rest_api,
    )

    df = load_data(
        "https://example.test/products",
        source_type="rest",
    )

    assert df.equals(expected_df)