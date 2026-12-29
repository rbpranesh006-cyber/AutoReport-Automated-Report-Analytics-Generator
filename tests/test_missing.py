import pandas as pd
import pytest

from autoreport.analysis.missing import missing_value_analysis


def test_missing_value_analysis():
    df = pd.DataFrame({
        "Product": ["Laptop", "Mouse", None, "Keyboard"],
        "Quantity": [2, None, 5, None],
        "Price": [100, 200, 300, 400],
    })

    result = missing_value_analysis(df)

    assert result.loc["Product", "missing_count"] == 1
    assert result.loc["Product", "missing_percentage"] == 25.0
    assert result.loc["Product", "available_count"] == 3
    assert result.loc["Quantity", "missing_count"] == 2
    assert result.loc["Quantity", "status"] == "Missing"
    assert result.loc["Price", "status"] == "Complete"


def test_no_missing_values():
    df = pd.DataFrame({
        "Product": ["Laptop", "Mouse"],
        "Quantity": [2, 5],
    })

    result = missing_value_analysis(df)

    assert result["missing_count"].sum() == 0
    assert all(result["status"] == "Complete")


def test_empty_dataframe():
    with pytest.raises(ValueError, match="cannot be empty"):
        missing_value_analysis(pd.DataFrame())


def test_invalid_input_type():
    with pytest.raises(TypeError, match="pandas DataFrame"):
        missing_value_analysis([1, 2, 3])
