# Bulk Data Processing Platform

A portfolio project exploring reliable spreadsheet ingestion and validation with **Python, Django REST Framework, Pandas, NumPy and PostgreSQL**.

> **Status:** Initial API and validation implementation committed. Batched database persistence, authentication, asynchronous jobs and reproducible benchmarks remain on the roadmap.

## Implemented in this version

- Django REST Framework endpoint for CSV and XLSX uploads.
- 10 MB request-file size limit.
- Required-column checks for a small example schema: `name`, `email`, `amount`.
- Vectorized Pandas validation for missing names, invalid email formats and negative/non-numeric amounts.
- Structured row-level validation errors.
- Unit tests for validation rules.

## API

`POST /api/imports/validate/`

Send a multipart form-data request with a `file` field containing a CSV or XLSX file. The example schema must contain `name`, `email` and `amount`.

Example response:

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
          "field": "email",
          "code": "invalid_email",
          "message": "Enter a valid email address."
        }
      ]
    }
  ]
}
```

Row numbers are spreadsheet-style row numbers: the first data row is row 2 because row 1 contains column headers.

## Local development

Prerequisites: Python 3.11+ and PostgreSQL 15+.

1. Create and activate a virtual environment.
2. Install dependencies: `pip install -r requirements.txt`.
3. Copy `.env.example` to `.env` and configure the environment variables in your shell or environment manager. Django settings read environment variables; the example file is a reference, not automatically loaded.
4. Create the configured PostgreSQL database.
5. Run `python manage.py check`.
6. Run tests: `pytest`.
7. Start the API: `python manage.py runserver`.

The current validation endpoint does not persist uploaded records, so database migrations are not yet required for this feature.

## Technology

| Area | Technology |
|---|---|
| Language | Python |
| Backend API | Django, Django REST Framework |
| Data processing | Pandas, NumPy, openpyxl |
| Database target | PostgreSQL |
| Testing | pytest, pytest-django |

## Architecture

Client → Django REST API → Upload checks → Spreadsheet parsing → Vectorized validation → Structured validation report.

See [architecture notes](docs/architecture.md) and [benchmarking policy](docs/benchmarking.md).

## Next milestones

- [x] Project scope and architecture notes
- [x] Django project and validation API scaffold
- [x] Vectorized validation and unit tests
- [ ] Add API integration tests and malformed-file test coverage
- [ ] Add configurable schema and stronger file-content validation
- [ ] Add batch persistence and import job summaries
- [ ] Add authentication and authorization
- [ ] Publish reproducible benchmark results

## Engineering and data policy

This is an independent portfolio implementation. Employer code, confidential logic and real customer data are not included. Performance claims will be published only after reproducible tests, with validation time reported separately from database write time.

## License

MIT. See [LICENSE](LICENSE).
