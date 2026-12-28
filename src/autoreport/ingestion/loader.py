from pathlib import Path

import pandas as pd

from autoreport.ingestion.csv_reader import read_csv
from autoreport.ingestion.excel_reader import read_excel
from autoreport.ingestion.json_reader import read_json
from autoreport.ingestion.rest_reader import read_rest_api
from autoreport.ingestion.sqlite_reader import read_sqlite


def load_data(
    source: str | Path,
    source_type: str | None = None,
    table_name: str | None = None,
) -> pd.DataFrame:
    """Load data from a supported file or REST API source."""

    if source_type is None:
        suffix = Path(source).suffix.lower()

        extensions = {
            ".csv": "csv",
            ".xlsx": "excel",
            ".xls": "excel",
            ".json": "json",
            ".db": "sqlite",
            ".sqlite": "sqlite",
            ".sqlite3": "sqlite",
        }

        source_type = extensions.get(suffix)

    if source_type == "csv":
        return read_csv(source)

    if source_type == "excel":
        return read_excel(source)

    if source_type == "json":
        return read_json(source)

    if source_type == "sqlite":
        if table_name is None:
            raise ValueError("A table_name is required for SQLite sources.")

        return read_sqlite(source, table_name)

    if source_type == "rest":
        return read_rest_api(str(source))

    raise ValueError(f"Unsupported data source type: {source_type}")
