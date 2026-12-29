import pandas as pd
import pytest

from autoreport.analysis.correlation import correlation_analysis


def test_correlation_analysis():
    df = pd.DataFrame({
        "Quantity": [1, 2, 3, 4, 5],
        "Sales": [10, 20, 30, 40, 50],
        "Price": [50, 40, 30, 20, 10],
        "Product": ["A", "B", "C", "D", "E"],
    })

    result = correlation_analysis(df)

    assert result.loc["Quantity", "Sales"] == pytest.approx(1.0)
    assert result.loc["Quantity", "Price"] == pytest.approx(-1.0)
    assert "Product" not in result.columns


def test_correlation_diagonal():
    df = pd.DataFrame({
        "Quantity": [1, 2, 3, 4],
        "Sales": [10, 20, 30, 40],
    })

    result = correlation_analysis(df)

    assert result.loc["Quantity", "Quantity"] == pytest.approx(1.0)
    assert result.loc["Sales", "Sales"] == pytest.approx(1.0)


def test_insufficient_numeric_columns():
    df = pd.DataFrame({
        "Quantity": [1, 2, 3],
        "Product": ["A", "B", "C"],
    })

    with pytest.raises(ValueError, match="At least two numeric columns"):
        correlation_analysis(df)


def test_invalid_input_type():
    with pytest.raises(TypeError, match="pandas DataFrame"):
        correlation_analysis([1, 2, 3])
