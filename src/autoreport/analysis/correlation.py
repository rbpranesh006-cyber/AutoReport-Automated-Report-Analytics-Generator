import pandas as pd


def correlation_analysis(df: pd.DataFrame) -> pd.DataFrame:
    """Calculate Pearson correlation between numeric columns."""

    if not isinstance(df, pd.DataFrame):
        raise TypeError("Input must be a pandas DataFrame.")

    if df.empty:
        raise ValueError("Input DataFrame cannot be empty.")

    numeric_df = df.select_dtypes(include="number")

    if numeric_df.shape[1] < 2:
        raise ValueError(
            "At least two numeric columns are required for correlation."
        )

    return numeric_df.corr(method="pearson")
