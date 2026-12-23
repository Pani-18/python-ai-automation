import pandas as pd
from datadiff.quality import quality_checks

def test_missing_and_duplicate_values_are_counted():
    frame = pd.DataFrame([{"id": 1, "name": "A"}, {"id": 1, "name": None}, {"id": None, "name": "C"}])
    result = quality_checks(frame, "id")
    assert result["duplicate_key_rows"] == 1
    assert result["missing_key_rows"] == 1
    assert result["missing_cells"] == 2
