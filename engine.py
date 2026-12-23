from dataclasses import dataclass
import pandas as pd
from .quality import quality_checks

@dataclass
class ComparisonResult:
    key: str
    added: list
    removed: list
    changed: list
    unchanged_count: int
    old_quality: dict
    new_quality: dict
    added_columns: list
    removed_columns: list

    def summary(self):
        return {
            "key": self.key,
            "added_records": len(self.added),
            "removed_records": len(self.removed),
            "changed_records": len(self.changed),
            "unchanged_records": self.unchanged_count,
            "schema_added_columns": self.added_columns,
            "schema_removed_columns": self.removed_columns,
            "baseline_quality": self.old_quality,
            "current_quality": self.new_quality,
        }

def _records(frame):
    return frame.astype(object).where(pd.notna(frame), None).to_dict(orient="records")

def compare_frames(old: pd.DataFrame, new: pd.DataFrame, key: str) -> ComparisonResult:
    if key not in old.columns or key not in new.columns:
        raise ValueError(f"Key '{key}' must exist in both datasets")
    if old[key].dropna().duplicated().any() or new[key].dropna().duplicated().any():
        raise ValueError(f"Key '{key}' contains duplicates; resolve them before comparison")
    old_valid = old.loc[old[key].notna()].set_index(key, drop=False)
    new_valid = new.loc[new[key].notna()].set_index(key, drop=False)
    old_keys, new_keys = set(old_valid.index), set(new_valid.index)
    added_keys = sorted(new_keys - old_keys, key=str)
    removed_keys = sorted(old_keys - new_keys, key=str)
    common_keys = sorted(old_keys & new_keys, key=str)
    shared_cols = sorted((set(old.columns) & set(new.columns)) - {key})
    changed, unchanged = [], 0
    for record_key in common_keys:
        before, after = old_valid.loc[record_key], new_valid.loc[record_key]
        differences = {}
        for col in shared_cols:
            left, right = before[col], after[col]
            lm, rm = pd.isna(left), pd.isna(right)
            if not ((lm and rm) or (not lm and not rm and left == right)):
                differences[col] = {"before": None if lm else left, "after": None if rm else right}
        if differences:
            changed.append({"key": record_key, "changes": differences})
        else:
            unchanged += 1
    return ComparisonResult(
        key, _records(new_valid.loc[added_keys].reset_index(drop=True)) if added_keys else [],
        _records(old_valid.loc[removed_keys].reset_index(drop=True)) if removed_keys else [],
        changed, unchanged, quality_checks(old, key), quality_checks(new, key),
        sorted(set(new.columns)-set(old.columns)), sorted(set(old.columns)-set(new.columns))
    )
