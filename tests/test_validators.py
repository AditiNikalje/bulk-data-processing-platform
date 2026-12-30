import pandas as pd
import pytest

from backend.imports.validators import validate_records


def test_validate_records_counts_valid_and_invalid_rows():
    frame = pd.DataFrame([
        {"name": "Asha", "email": "asha@example.com", "amount": 120},
        {"name": "", "email": "not-an-email", "amount": -4},
    ])

    result = validate_records(frame)

    assert result.total_rows == 2
    assert result.valid_rows == 1
    assert result.invalid_rows == 1
    assert result.errors[0]["row"] == 3
    assert {item["field"] for item in result.errors[0]["errors"]} == {"name", "email", "amount"}


def test_validate_records_rejects_missing_columns():
    with pytest.raises(ValueError, match="Missing required columns"):
        validate_records(pd.DataFrame([{"name": "Asha"}]))


def test_validate_records_accepts_zero_amount():
    frame = pd.DataFrame([{"name": "Asha", "email": "asha@example.com", "amount": 0}])

    result = validate_records(frame)

    assert result.valid_rows == 1
    assert result.invalid_rows == 0
