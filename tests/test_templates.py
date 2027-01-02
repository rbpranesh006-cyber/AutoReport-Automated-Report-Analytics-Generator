import pytest
import yaml

from autoreport.reports.template_loader import load_template, validate_template


VALID_CONFIG = {
    "report": {
        "title": "Test Analytics Report",
        "description": "Test description",
    },
    "output": {
        "format": "html",
        "filename": "report.html",
    },
    "analysis": {
        "sections": ["statistics", "trends"],
    },
    "charts": [
        {"type": "bar", "x": "Product", "y": "Sales"},
    ],
}


def write_yaml(tmp_path, config):
    file_path = tmp_path / "template.yaml"
    file_path.write_text(yaml.safe_dump(config), encoding="utf-8")
    return file_path


def test_load_valid_template(tmp_path):
    file_path = write_yaml(tmp_path, VALID_CONFIG)

    result = load_template(file_path)

    assert result["report"]["title"] == "Test Analytics Report"
    assert result["output"]["format"] == "html"


def test_load_project_default_template():
    result = load_template("templates/default_report.yaml")

    assert result["report"]["title"] == "AutoReport Analytics Report"
    assert len(result["charts"]) == 4


def test_validate_valid_template():
    result = validate_template(VALID_CONFIG)

    assert result == VALID_CONFIG


def test_invalid_yaml_raises_value_error(tmp_path):
    file_path = tmp_path / "invalid.yaml"
    file_path.write_text("report: [invalid", encoding="utf-8")

    with pytest.raises(ValueError, match="Invalid YAML"):
        load_template(file_path)


def test_empty_yaml_raises_value_error(tmp_path):
    file_path = tmp_path / "empty.yaml"
    file_path.write_text("", encoding="utf-8")

    with pytest.raises(ValueError, match="YAML mapping"):
        load_template(file_path)


def test_missing_required_section():
    config = VALID_CONFIG.copy()
    del config["charts"]

    with pytest.raises(ValueError, match="Missing required sections"):
        validate_template(config)


def test_blank_report_title():
    config = {
        **VALID_CONFIG,
        "report": {"title": "   "},
    }

    with pytest.raises(ValueError, match="non-empty string"):
        validate_template(config)


def test_invalid_output_format():
    config = {
        **VALID_CONFIG,
        "output": {"format": "docx", "filename": "report.docx"},
    }

    with pytest.raises(ValueError, match="html or pdf"):
        validate_template(config)


def test_filename_extension_must_match_format():
    config = {
        **VALID_CONFIG,
        "output": {"format": "html", "filename": "report.pdf"},
    }

    with pytest.raises(ValueError, match="extension must match"):
        validate_template(config)


def test_invalid_analysis_section():
    config = {
        **VALID_CONFIG,
        "analysis": {"sections": ["unknown_section"]},
    }

    with pytest.raises(ValueError, match="unsupported section"):
        validate_template(config)


def test_charts_must_be_a_list():
    config = {**VALID_CONFIG, "charts": "bar"}

    with pytest.raises(ValueError, match="Charts must be a list"):
        validate_template(config)


def test_chart_must_be_a_mapping():
    config = {**VALID_CONFIG, "charts": ["bar"]}

    with pytest.raises(ValueError, match="must be a mapping"):
        validate_template(config)


def test_unsupported_chart_type():
    config = {
        **VALID_CONFIG,
        "charts": [{"type": "histogram", "x": "Product", "y": "Sales"}],
    }

    with pytest.raises(ValueError, match="Unsupported chart type"):
        validate_template(config)


def test_chart_requires_x_and_y():
    config = {
        **VALID_CONFIG,
        "charts": [{"type": "bar", "x": "Product"}],
    }

    with pytest.raises(ValueError, match="Chart 'y'"):
        validate_template(config)


def test_missing_template_file():
    with pytest.raises(FileNotFoundError):
        load_template("templates/does_not_exist.yaml")


@pytest.mark.parametrize(
    "invalid_format",
    [["html"], {"format": "html"}, None],
)
def test_invalid_output_format_type(invalid_format):
    config = {
        **VALID_CONFIG,
        "output": {"format": invalid_format, "filename": "report.html"},
    }

    with pytest.raises((ValueError, TypeError)):
        validate_template(config)


@pytest.mark.parametrize(
    "invalid_chart_type",
    [["bar"], {"type": "bar"}, None],
)
def test_invalid_chart_type_value(invalid_chart_type):
    config = {
        **VALID_CONFIG,
        "charts": [
            {"type": invalid_chart_type, "x": "Product", "y": "Sales"}
        ],
    }

    with pytest.raises((ValueError, TypeError)):
        validate_template(config)
