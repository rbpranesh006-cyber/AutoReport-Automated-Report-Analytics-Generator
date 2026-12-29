import pandas as pd


def descriptive_statistics(df: pd.DataFrame) -> pd.DataFrame:
    """Calculate descriptive statistics for numeric columns."""

    if not isinstance(df, pd.DataFrame):
        raise TypeError("Input must be a pandas DataFrame.")

    if df.empty:
        raise ValueError("Input DataFrame cannot be empty.")

    numeric_df = df.select_dtypes(include="number")

    if numeric_df.empty:
        raise ValueError("No numeric columns found in the DataFrame.")

    result = numeric_df.describe().T

    result["median"] = numeric_df.median()
    result["mode"] = numeric_df.mode().iloc[0]
    result["missing_values"] = numeric_df.isna().sum()

    return result
