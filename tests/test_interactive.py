import pandas as pd
import pytest
from plotly.graph_objects import Figure

from autoreport.visualization.interactive import create_interactive_chart


@pytest.fixture
def sample_data():
    return pd.DataFrame({
        "Product": ["Laptop", "Phone", "Tablet", "Watch"],
        "Sales": [100, 200, 150, 80],
        "Profit": [20, 50, 30, 10],
    })


@pytest.mark.parametrize(
    "chart_type, x, y",
    [
        ("bar", "Product", "Sales"),
        ("line", "Product", "Sales"),
        ("pie", "Product", "Sales"),
        ("scatter", "Sales", "Profit"),
    ],
)
def test_interactive_chart_types(sample_data, chart_type, x, y):
    fig = create_interactive_chart(sample_data, chart_type, x, y)

    assert isinstance(fig, Figure)


def test_unsupported_chart_type(sample_data):
    with pytest.raises(ValueError, match="Unsupported chart type"):
        create_interactive_chart(sample_data, "histogram", "Product", "Sales")


def test_missing_column(sample_data):
    with pytest.raises(ValueError, match="Column not found"):
        create_interactive_chart(sample_data, "bar", "Product", "Revenue")


def test_empty_dataframe():
    with pytest.raises(ValueError, match="cannot be empty"):
        create_interactive_chart(
            pd.DataFrame(),
            "bar",
            "Product",
            "Sales",
        )


def test_non_numeric_y_column(sample_data):
    with pytest.raises(ValueError, match="numeric"):
        create_interactive_chart(sample_data, "bar", "Product", "Product")


def test_scatter_requires_numeric_x(sample_data):
    with pytest.raises(ValueError, match="numeric x"):
        create_interactive_chart(sample_data, "scatter", "Product", "Sales")


@pytest.mark.parametrize(
    "values",
    [
        [-10, 20, 30, 40],
        [0, 0, 0, 0],
    ],
)
def test_invalid_pie_values(values):
    df = pd.DataFrame({
        "Product": ["A", "B", "C", "D"],
        "Sales": values,
    })

    with pytest.raises(ValueError, match="Pie chart values"):
        create_interactive_chart(df, "pie", "Product", "Sales")
