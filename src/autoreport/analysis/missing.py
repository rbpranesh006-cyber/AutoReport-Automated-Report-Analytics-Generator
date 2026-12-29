import pandas as pd


def missing_value_analysis(df: pd.DataFrame) -> pd.DataFrame:
    """Analyze missing values in each DataFrame column."""

    if not isinstance(df, pd.DataFrame):
        raise TypeError("Input must be a pandas DataFrame.")

    if df.empty:
        raise ValueError("Input DataFrame cannot be empty.")

    total_rows = len(df)

    result = pd.DataFrame({
        "missing_count": df.isna().sum(),
        "missing_percentage": (df.isna().sum() / total_rows) * 100,
        "available_count": df.notna().sum(),
    })

    result["status"] = result["missing_count"].apply(
        lambda count: "Missing" if count > 0 else "Complete"
    )

    return result
