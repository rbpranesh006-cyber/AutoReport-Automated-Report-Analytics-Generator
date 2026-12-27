import sqlite3

import pandas as pd
import pytest

from autoreport.ingestion.sqlite_reader import read_sqlite


def test_read_valid_sqlite(tmp_path):
    db_file = tmp_path / "sample.db"

    with sqlite3.connect(db_file) as connection:
        pd.DataFrame({
            "Name": ["Pranesh", "Arun"],
            "Age": [21, 22],
        }).to_sql("students", connection, index=False)

    df = read_sqlite(db_file, "students")

    assert len(df) == 2
    assert list(df.columns) == ["Name", "Age"]
    assert df.iloc[0]["Name"] == "Pranesh"


def test_missing_sqlite_database():
    with pytest.raises(FileNotFoundError):
        read_sqlite("data/missing_test.db", "sales")


def test_missing_sqlite_table(tmp_path):
    db_file = tmp_path / "sample.db"

    with sqlite3.connect(db_file):
        pass

    with pytest.raises(ValueError, match="SQLite table not found"):
        read_sqlite(db_file, "missing_table")


def test_empty_sqlite_table(tmp_path):
    db_file = tmp_path / "empty.db"

    with sqlite3.connect(db_file) as connection:
        connection.execute(
            "CREATE TABLE sales (Product TEXT, Quantity INTEGER)"
        )

    df = read_sqlite(db_file, "sales")

    assert df.empty
    assert list(df.columns) == ["Product", "Quantity"]
