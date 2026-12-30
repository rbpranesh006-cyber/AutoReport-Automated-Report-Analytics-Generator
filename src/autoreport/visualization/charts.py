import pandas as pd
import matplotlib.pyplot as plt


def create_chart(
    df: pd.DataFrame,
    chart_type: str,
    x: str,
    y: str | None = None,
):
    """Create a chart using the provided DataFrame."""

    if not isinstance(df, pd.DataFrame):
        raise TypeError("Input must be a pandas DataFrame.")

    if df.empty:
        raise ValueError("Input DataFrame cannot be empty.")

    if x not in df.columns:
        raise ValueError(f"Column not found: {x}")

    if y is not None and y not in df.columns:
        raise ValueError(f"Column not found: {y}")

    if chart_type not in {"bar", "line", "pie", "scatter"}:
        raise ValueError(
            "Unsupported chart type. Choose bar, line, pie, or scatter."
        )

    if y is None:
        raise ValueError(f"{chart_type.capitalize()} chart requires a y column.")

    if not pd.api.types.is_numeric_dtype(df[y]):
        raise ValueError("Y column must contain numeric values.")

    if chart_type == "scatter" and not pd.api.types.is_numeric_dtype(df[x]):
        raise ValueError("Scatter chart requires a numeric x column.")

    if chart_type == "pie":
        if (df[y] < 0).any() or df[y].sum() <= 0:
            raise ValueError("Pie chart values must be non-negative with a positive total.")

    fig, ax = plt.subplots(figsize=(8, 5))

    if chart_type == "bar":
        ax.bar(df[x], df[y])
        ax.set_xlabel(x)
        ax.set_ylabel(y)

    elif chart_type == "line":
        ax.plot(df[x], df[y], marker="o")
        ax.set_xlabel(x)
        ax.set_ylabel(y)

    elif chart_type == "pie":
        ax.pie(df[y], labels=df[x], autopct="%1.1f%%")

    elif chart_type == "scatter":
        ax.scatter(df[x], df[y])
        ax.set_xlabel(x)
        ax.set_ylabel(y)

    ax.set_title(f"{chart_type.capitalize()} Chart")
    fig.tight_layout()

    return fig
