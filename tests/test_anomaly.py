import pandas as pd
import pytest

from autoreport.analysis.anomaly import detect_anomalies


def test_detect_high_outlier():
    df = pd.DataFrame({
        "sales": [10, 12, 11, 13, 12, 100]
    })

    result = detect_anomalies(df, "sales")

    assert result["is_anomaly"].iloc[-1] == True


def test_normal_values_not_anomalies():
    df = pd.DataFrame({
        "sales": [10, 12, 11, 13, 12, 100]
    })

    result = detect_anomalies(df, "sales")

    assert result["is_anomaly"].iloc[0] == False
    assert result["is_anomaly"].iloc[1] == False


def test_original_dataframe_not_modified():
    df = pd.DataFrame({
        "sales": [10, 12, 11, 13, 12, 100]
    })

    original = df.copy()

    detect_anomalies(df, "sales")

    pd.testing.assert_frame_equal(df, original)


def test_empty_dataframe():
    df = pd.DataFrame()

    with pytest.raises(ValueError):
        detect_anomalies(df, "sales")


def test_missing_column():
    df = pd.DataFrame({
        "sales": [10, 20, 30]
    })

    with pytest.raises(ValueError):
        detect_anomalies(df, "revenue")