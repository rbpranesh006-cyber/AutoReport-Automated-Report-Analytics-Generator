
import pandas as pd


def detect_anomalies(
    df: pd.DataFrame,
    column: str,
) -> pd.DataFrame:
    """Detect numeric anomalies using the IQR method."""

    if not isinstance(df, pd.DataFrame):
        raise TypeError("Input must be a pandas DataFrame.")

    if df.empty:
        raise ValueError("Input DataFrame cannot be empty.")

    if column not in df.columns:
        raise ValueError(f"Column not found: {column}")

    values = pd.to_numeric(df[column], errors="coerce")

    valid_values = values.dropna()

    if valid_values.empty:
        raise ValueError("No valid numeric values found.")

    q1 = valid_values.quantile(0.25)
    q3 = valid_values.quantile(0.75)

    iqr = q3 - q1

    lower_limit = q1 - (1.5 * iqr)
    upper_limit = q3 + (1.5 * iqr)

    result = df.copy()

    result["is_anomaly"] = (
        (values < lower_limit) |
        (values > upper_limit)
    ).fillna(False)

    result["lower_limit"] = lower_limit
    result["upper_limit"] = upper_limit

    return result
