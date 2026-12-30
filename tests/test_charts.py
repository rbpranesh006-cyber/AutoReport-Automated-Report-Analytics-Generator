import matplotlib.pyplot as plt
import pandas as pd
import pytest
from matplotlib.figure import Figure

from autoreport.visualization.charts import create_chart


@pytest.fixture
def sample_data():
    return pd.DataFrame({
        "Product": ["A", "B", "C"],
        "Sales": [100, 200, 150],
        "Profit": [20, 50, 35],
    })


@pytest.mark.parametrize("chart_type", ["bar", "line", "pie", "scatter"])
def test_create_chart_types(sample_data, chart_type):
    if chart_type == "scatter":
        fig = create_chart(sample_data, chart_type, "Sales", "Profit")
    else:
        fig = create_chart(sample_data, chart_type, "Product", "Sales")

    assert isinstance(fig, Figure)
    assert len(fig.axes) == 1

    plt.close(fig)


def test_invalid_chart_type(sample_data):
    with pytest.raises(ValueError, match="Unsupported chart type"):
        create_chart(sample_data, "histogram", "Product", "Sales")


def test_missing_column(sample_data):
    with pytest.raises(ValueError, match="Column not found"):
        create_chart(sample_data, "bar", "Unknown", "Sales")
