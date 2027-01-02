import pandas as pd
import plotly.express as px
import plotly.graph_objects as go


def create_interactive_chart(
    df: pd.DataFrame,
    chart_type: str,
    x: str,
    y: str | None = None,
) -> go.Figure:
    """Create an interactive chart using Plotly."""

    if not isinstance(df, pd.DataFrame):
        raise TypeError("Input must be a pandas DataFrame.")

    if df.empty:
        raise ValueError("Input DataFrame cannot be empty.")

    if x not in df.columns:
        raise ValueError(f"Column not found: {x}")

    if chart_type not in {"bar", "line", "pie", "scatter"}:
        raise ValueError(
            "Unsupported chart type. Choose bar, line, pie, or scatter."
        )

    if y is None:
        raise ValueError(
            f"{chart_type.capitalize()} chart requires a y column."
        )

    if y not in df.columns:
        raise ValueError(f"Column not found: {y}")

    if not pd.api.types.is_numeric_dtype(df[y]):
        raise ValueError("Y column must contain numeric values.")

    if chart_type == "scatter" and not pd.api.types.is_numeric_dtype(df[x]):
        raise ValueError("Scatter chart requires a numeric x column.")

    if chart_type == "pie":
        if (df[y] < 0).any() or df[y].sum() <= 0:
            raise ValueError(
                "Pie chart values must be non-negative with a positive total."
            )

    if chart_type == "bar":
        fig = px.bar(df, x=x, y=y, title="Interactive Bar Chart")

    elif chart_type == "line":
        fig = px.line(
            df,
            x=x,
            y=y,
            markers=True,
            title="Interactive Line Chart",
        )

    elif chart_type == "pie":
        fig = px.pie(
            df,
            names=x,
            values=y,
            title="Interactive Pie Chart",
        )

    else:
        fig = px.scatter(
            df,
            x=x,
            y=y,
            title="Interactive Scatter Chart",
        )

    fig.update_layout(
        template="plotly_white",
        hovermode="closest",
    )

    return fig
