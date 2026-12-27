import pandas as pd
import pytest

from autoreport.ingestion.excel_reader import read_excel


def test_read_valid_excel(tmp_path):
    excel_file = tmp_path / "sample.xlsx"
    df = pd.DataFrame({
        "Name": ["Pranesh", "Arun"],
        "Age": [21, 22],
    })
    df.to_excel(excel_file, index=False)

    result = read_excel(excel_file)

    assert len(result) == 2
    assert list(result.columns) == ["Name", "Age"]
    assert result.iloc[0]["Name"] == "Pranesh"


def test_missing_excel_file():
    with pytest.raises(FileNotFoundError):
        read_excel("data/missing_test.xlsx")


def test_empty_excel_file(tmp_path):
    excel_file = tmp_path / "empty.xlsx"
    pd.DataFrame().to_excel(excel_file, index=False)

    with pytest.raises(ValueError, match="Excel file is empty"):
        read_excel(excel_file)
