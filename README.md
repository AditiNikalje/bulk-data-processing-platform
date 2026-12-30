# Bulk Data Processing Platform

A portfolio project exploring reliable, high-throughput spreadsheet ingestion and validation with **Python, Django REST Framework, Pandas, NumPy and PostgreSQL**.

> **Status:** Repository foundation. The implementation, automated tests and reproducible benchmarks are being developed incrementally. Features described as planned below are not yet available.

## Problem

Spreadsheet imports become difficult to operate as files grow: row-by-row validation is slow, users need actionable feedback for invalid records, and large writes should be handled in bounded batches.

This project demonstrates an API-driven approach with an emphasis on correctness, observability and maintainability.

## Planned capabilities

- Upload spreadsheet files through a REST API.
- Validate columns, required values, types and business rules.
- Use vectorized Pandas/NumPy operations where they improve throughput.
- Separate validation from persistence so each stage can be measured.
- Process valid records in configurable batches.
- Return structured row-level validation errors.
- Track import job status and processing summaries.
- Cover validation and API behaviour with automated tests.

## Technology

| Area | Technology |
|---|---|
| Language | Python |
| Backend API | Django, Django REST Framework |
| Data processing | Pandas, NumPy, openpyxl |
| Database | PostgreSQL |
| Testing | pytest, pytest-django |
| API verification | Postman / HTTP client |

## Architecture at a glance

Client → Django REST API → Upload and file checks → Parsing and normalization → Vectorized validation → Batched persistence → PostgreSQL

See [architecture notes](docs/architecture.md) for intended boundaries and design decisions.

## Local development

The application scaffold is being added. Exact setup commands, environment variables and migration steps will be documented alongside the backend implementation.

Planned prerequisites: Python 3.11+, PostgreSQL 15+, pip and virtualenv.

Do not commit customer spreadsheets, employer data, credentials, database dumps or environment files. Use synthetic sample data only.

## Performance and correctness

Performance claims will be published only with reproducible benchmarks recording dataset size and schema, hardware and package versions, validation time separately from database write time, batch size, and correctness checks.

A previous work scenario motivated this portfolio project, but employer code, data and confidential implementation details are not included. Any benchmark published here will be measured against this independent implementation.

## Roadmap

- [x] Establish project scope and architecture notes
- [ ] Add Django project and REST API scaffold
- [ ] Implement spreadsheet parsing and schema checks
- [ ] Implement vectorized validation
- [ ] Add batch persistence and job summaries
- [ ] Add unit and API tests
- [ ] Publish reproducible benchmark results
- [ ] Add example requests and response payloads

## License

This project is licensed under the MIT License. See [LICENSE](LICENSE).
