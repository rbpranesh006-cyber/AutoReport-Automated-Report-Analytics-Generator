import pandas as pd
import pytest

from autoreport.analysis.trends import trend_analysis


def test_daily_trend():
    df = pd.DataFrame({
        "Date": ["2026-01-01", "2026-01-01", "2026-01-02"],
        "Sales": [100, 200, 150],
    })

    result = trend_analysis(df, "Date", "Sales", "D")

    assert result.loc["2026-01-01", "total"] == 300
    assert result.loc["2026-01-02", "total"] == 150


def test_weekly_trend():
    df = pd.DataFrame({
        "Date": ["2026-01-05", "2026-01-06", "2026-01-12"],
        "Sales": [100, 200, 300],
    })

    result = trend_analysis(df, "Date", "Sales", "W")

    assert result["total"].sum() == 600
    assert len(result) == 2


def test_monthly_trend():
    df = pd.DataFrame({
        "Date": ["2026-01-05", "2026-01-20", "2026-02-10"],
        "Sales": [100, 200, 300],
    })

    result = trend_analysis(df, "Date", "Sales", "ME")

    assert result["total"].sum() == 600
    assert len(result) == 2


def test_invalid_dates_are_ignored():
    df = pd.DataFrame({
        "Date": ["invalid", "2026-01-02"],
        "Sales": [100, 200],
    })

    result = trend_analysis(df, "Date", "Sales")

    assert result["total"].sum() == 200


def test_missing_column():
    df = pd.DataFrame({
        "Date": ["2026-01-01"],
        "Sales": [100],
    })

    with pytest.raises(ValueError, match="Value column not found"):
        trend_analysis(df, "Date", "Revenue")

def test_moving_average():
    df = pd.DataFrame({
        "Date": [
            "2026-01-01",
            "2026-01-02",
            "2026-01-03",
            "2026-01-04",
        ],
        "Sales": [100, 200, 300, 400],
    })

    result = trend_analysis(df, "Date", "Sales")

    assert result.loc["2026-01-03", "moving_average"] == 200
    assert result.loc["2026-01-04", "moving_average"] == 300


def test_growth_rate():
    df = pd.DataFrame({
        "Date": [
            "2026-01-01",
            "2026-01-02",
            "2026-01-03",
        ],
        "Sales": [100, 200, 300],
    })

    result = trend_analysis(df, "Date", "Sales")

    assert pd.isna(result.iloc[0]["growth_rate"])
    assert result.iloc[1]["growth_rate"] == 100
    assert result.iloc[2]["growth_rate"] == 50
