import pandas as pd
import pytest

from autoreport.analysis.statistics import descriptive_statistics


def test_descriptive_statistics():
    df = pd.DataFrame({
        "Quantity": [2, 4, 4, 6, 8],
        "Price": [100, 200, 200, 300, 400],
    })

    result = descriptive_statistics(df)

    assert result.loc["Quantity", "mean"] == 4.8
    assert result.loc["Quantity", "median"] == 4
    assert result.loc["Quantity", "mode"] == 4
    assert result.loc["Quantity", "min"] == 2
    assert result.loc["Quantity", "max"] == 8


def test_empty_dataframe():
    with pytest.raises(ValueError, match="cannot be empty"):
        descriptive_statistics(pd.DataFrame())


def test_no_numeric_columns():
    df = pd.DataFrame({"Product": ["Laptop", "Mouse"]})

    with pytest.raises(ValueError, match="No numeric columns"):
        descriptive_statistics(df)


def test_invalid_input_type():
    with pytest.raises(TypeError, match="pandas DataFrame"):
        descriptive_statistics([1, 2, 3])
