# Architecture and design notes

## Goals

1. Keep HTTP handling separate from data processing.
2. Validate data before persistence.
3. Prefer vectorized operations for column-level rules where practical.
4. Bound memory and transaction size with configurable batches.
5. Make invalid rows and processing failures understandable to API clients.
6. Measure each pipeline stage independently.

## Proposed pipeline

1. **Request validation** — authenticate the caller, enforce upload limits and accept supported file types.
2. **File parsing** — read the workbook and normalize headers and values.
3. **Schema validation** — verify required columns and supported data types.
4. **Business validation** — apply vectorized checks where practical; use explicit row-level logic only for rules that cannot be expressed cleanly as array operations.
5. **Result partitioning** — separate valid rows from invalid rows and retain source row numbers.
6. **Persistence** — write valid records in bounded batches inside well-defined transaction boundaries.
7. **Job summary** — report accepted, rejected and failed counts with actionable error details.

## Design considerations

### Vectorized validation

Pandas and NumPy can apply many checks to whole columns or arrays, avoiding Python-level loops over every cell. Vectorization is not automatically faster for every rule; benchmark representative data and keep complex rules readable.

### Batch writes

Batch size should be configurable and tested against the target database. The implementation should define whether a failed batch rolls back only that batch or the complete import. That behaviour must be explicit in the API contract.

### Error reporting

Each validation error should identify the source row, field, stable error code and human-readable message. Avoid returning sensitive input values unless there is a clear product requirement.

### File safety

Enforce file-size and row limits, validate content rather than trusting the extension, generate server-side file names, and clean up temporary files. Never execute macros or formulas from uploaded workbooks.

### API and job lifecycle

The initial implementation may process requests synchronously for simplicity. If asynchronous processing is introduced later, job state transitions and retry behaviour will be documented and tested.

## Observability

Capture structured logs and timings for parsing, validation and persistence separately. Do not log credentials or full spreadsheet contents.

## Benchmarking

See [benchmarking.md](benchmarking.md). No performance number should be published until the benchmark can be reproduced from this repository.
