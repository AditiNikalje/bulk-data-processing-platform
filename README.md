# Bulk Data Processing Platform

[![Tests](https://github.com/AditiNikalje/bulk-data-processing-platform/actions/workflows/tests.yml/badge.svg)](https://github.com/AditiNikalje/bulk-data-processing-platform/actions/workflows/tests.yml)

A Django REST Framework API for validating CSV and Excel uploads with **Python, Pandas and openpyxl**.

> **Current scope:** Synchronous file upload and validation with structured row-level feedback. This version does not persist uploaded records or run background jobs.

## What is implemented

- `POST /api/imports/validate/` accepts CSV and XLSX files as multipart form data.
- Rejects missing files, unsupported extensions and uploads larger than 10 MB.
- Checks the example schema: `name`, `email`, `amount`.
- Uses Pandas column operations for required-name, email-format and numeric/non-negative amount checks.
- Returns total, valid and invalid row counts plus field-level error codes and spreadsheet row numbers.
- Includes unit tests for validation logic and API tests for CSV/XLSX uploads and request errors.

## Example API request

Start the development server:

```bash
python manage.py runserver
```

Upload a CSV file:

```bash
curl -X POST http://127.0.0.1:8000/api/imports/validate/ \
  -F "file=@sample_data/valid_records.csv"
```

To see row-level validation errors, upload the mixed-validity fixture:

```bash
curl -X POST http://127.0.0.1:8000/api/imports/validate/ \\
  -F "file=@sample_data/mixed_records.csv"
```

The CSV must contain these headers:

```csv
name,email,amount
Asha,asha@example.com,120
Ravi,ravi@example.com,0
```

## Example response

For an upload containing one valid row and one invalid row:

```json
{
  "total_rows": 2,
  "valid_rows": 1,
  "invalid_rows": 1,
  "errors": [
    {
      "row": 3,
      "errors": [
        {
          "field": "name",
          "code": "required",
          "message": "Name is required."
        },
        {
          "field": "email",
          "code": "invalid_email",
          "message": "Enter a valid email address."
        },
        {
          "field": "amount",
          "code": "invalid_amount",
          "message": "Amount must be a number greater than or equal to zero."
        }
      ]
    }
  ]
}
```

Row numbers match spreadsheet numbering: row 1 contains headers, so the first data record is row 2.

## Validation rules

| Field | Rule |
|---|---|
| `name` | Must not be empty after trimming whitespace |
| `email` | Must match the project's basic email-format pattern |
| `amount` | Must be numeric and greater than or equal to zero |

The email check is a format check, not proof that an address exists or can receive mail.

## Run locally

Prerequisites: Python 3.11+ and pip.

1. Clone this repository and enter its directory.
2. Create and activate a virtual environment.
3. Install dependencies: `pip install -r requirements.txt`.
4. Run Django checks: `python manage.py check`.
5. Run tests: `pytest -q`.
6. Start the API: `python manage.py runserver`.

The current validation-only endpoint does not use the configured PostgreSQL database or persist uploaded records. PostgreSQL is the planned database for a future persistence milestone.

## Tests and continuous integration

GitHub Actions runs the Django system check and pytest suite on pushes and pull requests targeting `main`.

Test coverage includes:
- Valid and invalid row counts.
- Missing required columns.
- Zero-valued amounts.
- CSV upload response and row-level errors.
- XLSX upload response.
- Missing file and unsupported extension responses.

The workflow badge/status will reflect the latest GitHub Actions run. Do not treat a commit as proof that tests passed; check the workflow result.

## Architecture

```text
HTTP multipart upload
        |
        v
Django REST Framework endpoint
        |
        +--> file size and extension checks
        |
        v
CSV / XLSX parsing
        |
        v
Pandas validation
        |
        v
JSON summary + row-level errors
```

See [architecture notes](docs/architecture.md) and [benchmarking policy](docs/benchmarking.md).

## Screenshots

This is currently a backend API project and has no browser-based user interface. Genuine Postman/API-client screenshots should be captured after running the API and verifying the responses. See [screenshot capture instructions](docs/screenshots/README.md). No mock screenshots are presented as proof of execution.

## Roadmap

- [x] Django REST API scaffold
- [x] CSV and XLSX parsing
- [x] Vectorized validation rules
- [x] Unit and API test cases
- [x] GitHub Actions test workflow
- [ ] Validate file content/signature, not only extension
- [ ] Add configurable schemas and stronger input limits
- [ ] Add batch persistence and import summaries
- [ ] Add authentication and authorization
- [ ] Add asynchronous processing for large imports
- [ ] Add reproducible parsing, validation and persistence benchmarks

## Engineering notes

This is an independent portfolio implementation. It does not contain employer source code, confidential business logic or customer data. Performance claims will be published only after reproducible benchmarks. Validation time must be reported separately from database write time.

## License

MIT. See [LICENSE](LICENSE).
