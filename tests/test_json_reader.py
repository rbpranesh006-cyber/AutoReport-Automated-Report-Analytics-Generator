import pytest

from autoreport.ingestion.json_reader import read_json


def test_read_valid_json(tmp_path):
    json_file = tmp_path / "sample.json"
    json_file.write_text(
        '[{"Name": "Pranesh", "Age": 21}, '
        '{"Name": "Arun", "Age": 22}]',
        encoding="utf-8",
    )

    df = read_json(json_file)

    assert len(df) == 2
    assert list(df.columns) == ["Name", "Age"]
    assert df.iloc[0]["Name"] == "Pranesh"


def test_missing_json_file():
    with pytest.raises(FileNotFoundError):
        read_json("data/missing_test.json")


def test_empty_json_file(tmp_path):
    json_file = tmp_path / "empty.json"
    json_file.write_text("", encoding="utf-8")

    with pytest.raises(ValueError, match="Invalid JSON format"):
        read_json(json_file)


def test_invalid_json_file(tmp_path):
    json_file = tmp_path / "invalid.json"
    json_file.write_text("{invalid json}", encoding="utf-8")

    with pytest.raises(ValueError, match="Invalid JSON format"):
        read_json(json_file)
