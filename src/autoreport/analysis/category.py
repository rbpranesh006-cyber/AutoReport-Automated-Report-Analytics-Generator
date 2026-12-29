
import pandas as pd


def category_summary(
    df: pd.DataFrame,
    category_column: str,
    value_column: str,
) -> pd.DataFrame:
    """Generate summary statistics grouped by category."""

    if not isinstance(df, pd.DataFrame):
        raise TypeError("Input must be a pandas DataFrame.")

    if df.empty:
        raise ValueError("Input DataFrame cannot be empty.")

    if category_column not in df.columns:
        raise ValueError(
            f"Category column not found: {category_column}"
        )

    if value_column not in df.columns:
        raise ValueError(
            f"Value column not found: {value_column}"
        )

    values = pd.to_numeric(
        df[value_column],
        errors="coerce",
    )

    valid_data = pd.DataFrame({
        "category": df[category_column],
        "value": values,
    }).dropna()

    if valid_data.empty:
        raise ValueError(
            "No valid category and numeric value records found."
        )

    result = valid_data.groupby("category")["value"].agg(
        total="sum",
        average="mean",
        minimum="min",
        maximum="max",
        count="count",
    )

    return result.sort_values("total", ascending=False)
