from pathlib import Path

import pandas as pd


def read_excel(file_path: str | Path, sheet_name=0) -> pd.DataFrame:
    """Read an Excel file and return its contents as a DataFrame."""
    path = Path(file_path)

    if not path.exists():
        raise FileNotFoundError(f"Excel file not found: {path}")

    if not path.is_file():
        raise ValueError(f"Path is not a file: {path}")

    try:
        df = pd.read_excel(path, sheet_name=sheet_name)

        if df.empty:
            raise ValueError(f"Excel file is empty: {path}")

        return df

    except pd.errors.EmptyDataError as exc:
        raise ValueError(f"Excel file is empty: {path}") from exc
    except (ValueError, ImportError):
        raise
    except Exception as exc:
        raise ValueError(f"Invalid Excel file: {path}") from exc
