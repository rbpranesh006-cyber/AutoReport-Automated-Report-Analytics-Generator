import json
from urllib.error import HTTPError

import pandas as pd
import pytest

from autoreport.ingestion.rest_reader import read_rest_api


class FakeResponse:
    def __init__(self, data):
        self.data = data

    def __enter__(self):
        return self

    def __exit__(self, exc_type, exc_value, traceback):
        return False

    def read(self):
        return self.data


def test_read_valid_rest_api(monkeypatch):
    response_data = json.dumps([
        {"name": "Laptop", "price": 45000},
        {"name": "Mouse", "price": 500},
    ]).encode("utf-8")

    def fake_urlopen(request, timeout):
        return FakeResponse(response_data)

    monkeypatch.setattr(
        "autoreport.ingestion.rest_reader.urlopen",
        fake_urlopen,
    )

    df = read_rest_api("https://example.test/products")

    assert isinstance(df, pd.DataFrame)
    assert len(df) == 2
    assert list(df.columns) == ["name", "price"]


def test_read_rest_api_invalid_url():
    with pytest.raises(ValueError, match="valid HTTP or HTTPS"):
        read_rest_api("ftp://example.test/data")


def test_read_rest_api_invalid_json(monkeypatch):
    def fake_urlopen(request, timeout):
        return FakeResponse(b"invalid json")

    monkeypatch.setattr(
        "autoreport.ingestion.rest_reader.urlopen",
        fake_urlopen,
    )

    with pytest.raises(ValueError, match="invalid JSON"):
        read_rest_api("https://example.test/data")


def test_read_rest_api_http_error(monkeypatch):
    def fake_urlopen(request, timeout):
        raise HTTPError(
            request.full_url,
            404,
            "Not Found",
            None,
            None,
        )

    monkeypatch.setattr(
        "autoreport.ingestion.rest_reader.urlopen",
        fake_urlopen,
    )

    with pytest.raises(ValueError, match="HTTP error: 404"):
        read_rest_api("https://example.test/data")
