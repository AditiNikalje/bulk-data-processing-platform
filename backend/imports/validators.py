from __future__ import annotations

import re
from dataclasses import dataclass

import pandas as pd

EMAIL_PATTERN = re.compile(r"^[^@\s]+@[^@\s]+\.[^@\s]+$")


@dataclass(frozen=True)
class ValidationResult:
    total_rows: int
    valid_rows: int
    invalid_rows: int
    errors: list[dict]


def validate_records(frame: pd.DataFrame) -> ValidationResult:
    """Validate a simple example import schema using vectorized column operations."""
    required_columns = {"name", "email", "amount"}
    missing_columns = sorted(required_columns.difference(frame.columns))
    if missing_columns:
        raise ValueError(f"Missing required columns: {', '.join(missing_columns)}")

    normalized = frame.loc[:, ["name", "email", "amount"]].copy()
    normalized["name"] = normalized["name"].fillna("").astype(str).str.strip()
    normalized["email"] = normalized["email"].fillna("").astype(str).str.strip()
    amount = pd.to_numeric(normalized["amount"], errors="coerce")

    name_missing = normalized["name"].eq("")
    email_invalid = ~normalized["email"].str.match(EMAIL_PATTERN)
    amount_invalid = amount.isna() | amount.lt(0)

    errors = []
    for position in range(len(normalized)):
        row_errors = []
        if name_missing.iat[position]:
            row_errors.append({"field": "name", "code": "required", "message": "Name is required."})
        if email_invalid.iat[position]:
            row_errors.append({"field": "email", "code": "invalid_email", "message": "Enter a valid email address."})
        if amount_invalid.iat[position]:
            row_errors.append({"field": "amount", "code": "invalid_amount", "message": "Amount must be a number greater than or equal to zero."})
        if row_errors:
            errors.append({"row": position + 2, "errors": row_errors})

    invalid_rows = int((name_missing | email_invalid | amount_invalid).sum())
    total_rows = len(normalized)
    return ValidationResult(
        total_rows=total_rows,
        valid_rows=total_rows - invalid_rows,
        invalid_rows=invalid_rows,
        errors=errors,
    )
