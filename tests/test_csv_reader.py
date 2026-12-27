import pandas as pd
import pytest

from autoreport.ingestion.csv_reader import read_csv


def test_read_valid_csv(tmp_path):
    csv_file = tmp_path / "sample.csv"
    csv_file.write_text(
        "Name,Age\nPranesh,21\nArun,22\n",
        encoding="utf-8",
    )

    df = read_csv(csv_file)

    assert len(df) == 2
    assert list(df.columns) == ["Name", "Age"]
    assert df.iloc[0]["Name"] == "Pranesh"


def test_missing_csv_file():
    with pytest.raises(FileNotFoundError):
        read_csv("data/missing_test.csv")


def test_empty_csv_file(tmp_path):
    csv_file = tmp_path / "empty.csv"
    csv_file.write_text("", encoding="utf-8")

    with pytest.raises(ValueError, match="CSV file is empty"):
        read_csv(csv_file)
