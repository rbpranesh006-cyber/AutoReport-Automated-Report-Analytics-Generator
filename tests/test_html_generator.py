import pandas as pd
import pytest
import yaml

from autoreport.reports.html_generator import generate_html_report


@pytest.fixture
def sample_df():
    return pd.DataFrame({
        "Date": [
            "2026-01-01",
            "2026-01-02",
            "2026-01-03",
            "2026-01-04",
        ],
        "Product": ["A", "B", "C", "D"],
        "Sales": [100, 200, 150, 5000],
        "Profit": [10, 20, 15, 100],
    })


@pytest.fixture
def template_file(tmp_path):
    config = {
        "report": {
            "title": "AutoReport Test",
            "description": "HTML report test",
        },
        "output": {
            "format": "html",
            "filename": "report.html",
        },
        "analysis": {
            "sections": [
                "statistics",
                "trends",
                "anomalies",
                "missing_values",
                "correlation",
                "category_summary",
            ],
        },
        "charts": [
            {"type": "bar", "x": "Product", "y": "Sales"},
            {"type": "line", "x": "Date", "y": "Sales"},
            {"type": "pie", "x": "Product", "y": "Sales"},
            {"type": "scatter", "x": "Sales", "y": "Profit"},
        ],
    }

    path = tmp_path / "template.yaml"
    path.write_text(yaml.safe_dump(config), encoding="utf-8")
    return path


def test_generate_complete_html_report(
    sample_df,
    template_file,
    tmp_path,
):
    output = tmp_path / "reports" / "analytics.html"

    result = generate_html_report(
        sample_df,
        template_file,
        output,
    )

    assert result == output
    assert output.exists()

    html = output.read_text(encoding="utf-8")

    assert "AutoReport Test" in html
    assert "HTML report test" in html
    assert "Statistics" in html
    assert "Trends" in html
    assert "Anomalies" in html
    assert "Missing Values" in html
    assert "Correlation" in html
    assert "Category Summary" in html
    assert html.count("data:image/png;base64,") == 4


def test_report_escapes_html_content(tmp_path):
    df = pd.DataFrame({
        "Product": ["<script>alert('x')</script>", "B"],
        "Sales": [100, 200],
        "Profit": [10, 20],
    })

    config = {
        "report": {
            "title": "<script>alert('title')</script>",
            "description": "Security test",
        },
        "output": {
            "format": "html",
            "filename": "secure.html",
        },
        "analysis": {
            "sections": ["category_summary"],
        },
        "charts": [],
    }

    template = tmp_path / "secure.yaml"
    template.write_text(yaml.safe_dump(config), encoding="utf-8")

    output = generate_html_report(
        df,
        template,
        tmp_path / "secure.html",
    )

    html = output.read_text(encoding="utf-8")

    assert "<script>alert('title')</script>" not in html
    assert "&lt;script&gt;" in html


def test_rejects_non_dataframe(template_file, tmp_path):
    with pytest.raises(TypeError, match="pandas DataFrame"):
        generate_html_report(
            ["not", "a", "dataframe"],
            template_file,
            tmp_path / "report.html",
        )


def test_rejects_empty_dataframe(template_file, tmp_path):
    with pytest.raises(ValueError, match="cannot be empty"):
        generate_html_report(
            pd.DataFrame(),
            template_file,
            tmp_path / "report.html",
        )


def test_rejects_pdf_template(tmp_path):
    config = {
        "report": {"title": "PDF Test"},
        "output": {
            "format": "pdf",
            "filename": "report.pdf",
        },
        "analysis": {"sections": []},
        "charts": [],
    }

    template = tmp_path / "pdf.yaml"
    template.write_text(yaml.safe_dump(config), encoding="utf-8")

    with pytest.raises(ValueError, match="HTML output format"):
        generate_html_report(
            pd.DataFrame({"Sales": [10, 20]}),
            template,
            tmp_path / "report.html",
        )


def test_rejects_missing_chart_column(tmp_path):
    config = {
        "report": {"title": "Chart Test"},
        "output": {
            "format": "html",
            "filename": "report.html",
        },
        "analysis": {"sections": []},
        "charts": [
            {"type": "bar", "x": "Product", "y": "Missing"},
        ],
    }

    template = tmp_path / "chart.yaml"
    template.write_text(yaml.safe_dump(config), encoding="utf-8")

    df = pd.DataFrame({
        "Product": ["A", "B"],
        "Sales": [10, 20],
    })

    with pytest.raises(ValueError, match="Chart columns not found"):
        generate_html_report(
            df,
            template,
            tmp_path / "report.html",
        )
