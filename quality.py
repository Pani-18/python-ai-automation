import pandas as pd

def quality_checks(frame: pd.DataFrame, key: str) -> dict:
    if key not in frame.columns:
        raise ValueError(f"Key column '{key}' is missing")
    missing = {str(c): int(n) for c, n in frame.isna().sum().items() if n}
    valid_keys = frame[key].dropna()
    total_cells = frame.shape[0] * frame.shape[1]
    missing_cells = int(frame.isna().sum().sum())
    completeness = 100.0 if total_cells == 0 else round(100 * (1 - missing_cells / total_cells), 2)
    return {
        "row_count": int(len(frame)),
        "column_count": int(len(frame.columns)),
        "missing_cells": missing_cells,
        "missing_by_column": missing,
        "missing_key_rows": int(frame[key].isna().sum()),
        "duplicate_key_rows": int(valid_keys.duplicated(keep="first").sum()),
        "completeness_percent": completeness,
    }
