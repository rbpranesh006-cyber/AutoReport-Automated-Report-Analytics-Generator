
import math

import pandas as pd


def detect_anomalies(
    df: pd.DataFrame,
    column: str,
    method: str = "iqr",
    threshold: float = 3.0,
) -> pd.DataFrame:
    """Detect numeric anomalies using IQR or Z-score."""

    # Validate input DataFrame
    if not isinstance(df, pd.DataFrame):
        raise TypeError("Input must be a pandas DataFrame.")

    if df.empty:
        raise ValueError("Input DataFrame cannot be empty.")

    if column not in df.columns:
        raise ValueError(f"Column not found: {column}")

    # Validate detection method
    if method not in {"iqr", "zscore"}:
        raise ValueError("Method must be 'iqr' or 'zscore'.")

    # Validate threshold
    if (
        isinstance(threshold, bool)
        or not isinstance(threshold, (int, float))
        or not math.isfinite(threshold)
        or threshold <= 0
    ):
        raise ValueError(
            "Threshold must be a finite number greater than zero."
        )

    # Convert selected column to numeric values
    values = pd.to_numeric(df[column], errors="coerce")

    valid_values = values.dropna()

    if valid_values.empty:
        raise ValueError("No valid numeric values found.")

    # Copy original DataFrame to avoid modifying it
    result = df.copy()

    # IQR method
    if method == "iqr":
        q1 = valid_values.quantile(0.25)
        q3 = valid_values.quantile(0.75)

        iqr = q3 - q1

        lower_limit = q1 - (1.5 * iqr)
        upper_limit = q3 + (1.5 * iqr)

        result["is_anomaly"] = (
            (values < lower_limit)
            | (values > upper_limit)
        ).fillna(False)

        result["lower_limit"] = lower_limit
        result["upper_limit"] = upper_limit

    # Z-score method
    else:
        mean = valid_values.mean()
        std = valid_values.std()

        if std == 0:
            result["z_score"] = 0.0
            result["is_anomaly"] = False

        else:
            z_scores = (values - mean) / std

            result["z_score"] = z_scores

            result["is_anomaly"] = (
                z_scores.abs() > threshold
            ).fillna(False)

        result["threshold"] = threshold

    return result
