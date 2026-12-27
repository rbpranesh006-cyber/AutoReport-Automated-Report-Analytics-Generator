import sqlite3
from pathlib import Path

import pandas as pd


def read_sqlite(
    db_path: str | Path,
    table_name: str,
) -> pd.DataFrame:
    """Read a SQLite table and return its contents as a DataFrame."""
    path = Path(db_path)

    if not path.exists():
        raise FileNotFoundError(f"SQLite database not found: {path}")

    if not path.is_file():
        raise ValueError(f"Path is not a file: {path}")

    if not table_name.strip():
        raise ValueError("Table name cannot be empty.")

    try:
        with sqlite3.connect(path) as connection:
            cursor = connection.execute(
                "SELECT name FROM sqlite_master "
                "WHERE type = 'table' AND name = ?",
                (table_name,),
            )

            if cursor.fetchone() is None:
                raise ValueError(f"SQLite table not found: {table_name}")

            safe_table_name = '"' + table_name.replace('"', '""') + '"'
            query = f"SELECT * FROM {safe_table_name}"

            return pd.read_sql_query(query, connection)

    except sqlite3.DatabaseError as exc:
        raise ValueError(f"Invalid SQLite database: {path}") from exc
