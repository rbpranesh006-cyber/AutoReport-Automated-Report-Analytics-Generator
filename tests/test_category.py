import pandas as pd
import pytest

from autoreport.analysis.category import category_summary


def test_category_total():
    df = pd.DataFrame({
        "Category": ["Electronics", "Electronics", "Accessories"],
        "Sales": [1000, 2000, 500],
    })

    result = category_summary(df, "Category", "Sales")

    assert result.loc["Electronics", "total"] == 3000
    assert result.loc["Accessories", "total"] == 500


def test_category_average():
    df = pd.DataFrame({
        "Category": ["Electronics", "Electronics", "Accessories"],
        "Sales": [1000, 2000, 500],
    })

    result = category_summary(df, "Category", "Sales")

    assert result.loc["Electronics", "average"] == 1500
    assert result.loc["Accessories", "average"] == 500


def test_category_descending_order():
    df = pd.DataFrame({
        "Category": ["A", "B", "C"],
        "Sales": [100, 500, 300],
    })

    result = category_summary(df, "Category", "Sales")

    assert list(result.index) == ["B", "C", "A"]


def test_empty_dataframe():
    df = pd.DataFrame(columns=["Category", "Sales"])

    with pytest.raises(ValueError, match="cannot be empty"):
        category_summary(df, "Category", "Sales")


def test_missing_column():
    df = pd.DataFrame({
        "Category": ["Electronics"],
        "Sales": [1000],
    })

    with pytest.raises(ValueError, match="Value column not found"):
        category_summary(df, "Category", "Revenue")
