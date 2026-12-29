
import pandas as pd


def trend_analysis(
    df: pd.DataFrame,
    date_column: str,
    value_column: str,
    frequency: str = "D",
) -> pd.DataFrame:
    """Analyze numeric trends over daily, weekly, or monthly periods."""

    if not isinstance(df, pd.DataFrame):
        raise TypeError("Input must be a pandas DataFrame.")

    if df.empty:
        raise ValueError("Input DataFrame cannot be empty.")

    if date_column not in df.columns:
        raise ValueError(f"Date column not found: {date_column}")

    if value_column not in df.columns:
        raise ValueError(f"Value column not found: {value_column}")

    if frequency not in {"D", "W", "ME"}:
        raise ValueError("Frequency must be D, W, or ME.")

    # Convert date and numeric columns
    dates = pd.to_datetime(
        df[date_column],
        format="mixed",
        errors="coerce",
    )

    values = pd.to_numeric(
        df[value_column],
        errors="coerce",
    )

    # Remove invalid or missing records
    valid_data = pd.DataFrame({
        "date": dates,
        "value": values,
    }).dropna()

    if valid_data.empty:
        raise ValueError(
            "No valid date and numeric value records found."
        )

    # Sort records by date
    valid_data = valid_data.set_index("date").sort_index()

    # Calculate trend statistics
    result = valid_data["value"].resample(frequency).sum().to_frame(
        name="total"
    )

    result["average"] = (
        valid_data["value"].resample(frequency).mean()
    )

    result["change"] = result["total"].diff()

    result["moving_average"] = result["total"].rolling(window=3).mean()
    result["growth_rate"] = result["total"].pct_change(fill_method=None) * 100

    return result

