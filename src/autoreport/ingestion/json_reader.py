import json
from pathlib import Path

import pandas as pd


def read_json(file_path: str | Path) -> pd.DataFrame:
    """Read a JSON file and return its contents as a DataFrame."""
    path = Path(file_path)

    if not path.exists():
        raise FileNotFoundError(f"JSON file not found: {path}")

    if not path.is_file():
        raise ValueError(f"Path is not a file: {path}")

    try:
        with path.open("r", encoding="utf-8-sig") as file:
            data = json.load(file)

        if not data:
            raise ValueError(f"JSON file is empty: {path}")

        if not isinstance(data, list):
            raise ValueError("JSON must contain a list of objects.")

        if not all(isinstance(item, dict) for item in data):
            raise ValueError("Each JSON record must be an object.")

        return pd.DataFrame(data)

    except json.JSONDecodeError as exc:
        raise ValueError(f"Invalid JSON format: {path}") from exc

