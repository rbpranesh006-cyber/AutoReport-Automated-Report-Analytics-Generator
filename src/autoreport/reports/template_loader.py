from pathlib import Path

import yaml


ALLOWED_CHART_TYPES = {"bar", "line", "pie", "scatter"}
ALLOWED_OUTPUT_FORMATS = {"html", "pdf"}
ALLOWED_SECTIONS = {
    "statistics",
    "trends",
    "anomalies",
    "missing_values",
    "correlation",
    "category_summary",
}


def validate_template(config: dict) -> dict:
    """Validate the structure and values of a report template."""

    if not isinstance(config, dict):
        raise ValueError("Template must contain a YAML mapping.")

    required_sections = {"report", "output", "analysis", "charts"}
    missing_sections = required_sections - config.keys()

    if missing_sections:
        raise ValueError(
            f"Missing required sections: {', '.join(sorted(missing_sections))}"
        )

    report = config["report"]
    output = config["output"]
    analysis = config["analysis"]

    if not all(isinstance(item, dict) for item in (report, output, analysis)):
        raise ValueError("Report, output, and analysis must be mappings.")

    if not isinstance(report.get("title"), str) or not report["title"].strip():
        raise ValueError("Report title must be a non-empty string.")

    description = report.get("description", "")
    if not isinstance(description, str):
        raise ValueError("Report description must be a string.")

    output_format = output.get("format")
    if (
        not isinstance(output_format, str)
        or output_format not in ALLOWED_OUTPUT_FORMATS
    ):
        raise ValueError("Output format must be html or pdf.")

    filename = output.get("filename")
    if not isinstance(filename, str) or not filename.strip():
        raise ValueError("Output filename must be a non-empty string.")

    if Path(filename).suffix.lower() != f".{output_format}":
        raise ValueError("Output filename extension must match its format.")

    sections = analysis.get("sections")
    if not isinstance(sections, list):
        raise ValueError("Analysis sections must be a list.")

    if any(
        not isinstance(section, str) or section not in ALLOWED_SECTIONS
        for section in sections
    ):
        raise ValueError("Analysis contains an unsupported section.")

    charts = config["charts"]
    if not isinstance(charts, list):
        raise ValueError("Charts must be a list.")

    for chart in charts:
        if not isinstance(chart, dict):
            raise ValueError("Each chart configuration must be a mapping.")

        chart_type = chart.get("type")
        if (
            not isinstance(chart_type, str)
            or chart_type not in ALLOWED_CHART_TYPES
        ):
            raise ValueError("Unsupported chart type.")

        for field in ("x", "y"):
            if not isinstance(chart.get(field), str) or not chart[field].strip():
                raise ValueError(
                    f"Chart '{field}' must be a non-empty string."
                )

    return config


def load_template(file_path: str | Path) -> dict:
    """Load and validate a YAML report template."""

    path = Path(file_path)

    try:
        with path.open("r", encoding="utf-8") as file:
            config = yaml.safe_load(file)
    except yaml.YAMLError as exc:
        raise ValueError(f"Invalid YAML template: {exc}") from exc

    return validate_template(config)
