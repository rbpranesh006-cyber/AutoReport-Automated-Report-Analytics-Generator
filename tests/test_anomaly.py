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
def test_detect_anomaly_using_zscore():
    df = pd.DataFrame({
        "sales": [
            10, 12, 11, 13, 12,
            14, 15, 11, 13, 12,
            10, 14, 13, 12, 11,
            15, 10, 13, 12, 1000
        ]
    })

    result = detect_anomalies(
        df,
        "sales",
        method="zscore",
    )

    assert result["is_anomaly"].iloc[-1] == True
    assert result["is_anomaly"].iloc[0] == False


def test_invalid_anomaly_method():
    df = pd.DataFrame({
        "sales": [10, 20, 30, 40]
    })

    with pytest.raises(ValueError):
        detect_anomalies(
            df,
            "sales",
            method="invalid",
        )
        
def test_zscore_with_constant_values():
    df = pd.DataFrame({
        "sales": [10, 10, 10, 10, 10]
    })

    result = detect_anomalies(
        df,
        "sales",
        method="zscore",
    )

    assert (result["z_score"] == 0.0).all()
    assert not result["is_anomaly"].any()


@pytest.mark.parametrize("threshold", [0, float("nan"), float("inf")])
def test_invalid_zscore_threshold(threshold):
    df = pd.DataFrame({
        "sales": [10, 20, 30, 40, 50]
    })

    with pytest.raises(ValueError):
        detect_anomalies(
            df,
            "sales",
            method="zscore",
            threshold=threshold,
        )
