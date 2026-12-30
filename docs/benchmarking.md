# Benchmarking policy

This project will report performance only after a repeatable benchmark is implemented.

## Measurements to capture

| Stage | Measurement |
|---|---|
| Workbook parsing | elapsed time, rows and columns |
| Normalization | elapsed time |
| Validation | elapsed time and invalid-row count |
| Persistence | elapsed time, rows written and batch size |
| End-to-end | total elapsed time and peak memory, where available |

## Required benchmark context

Record the dataset generator and seed, dataset shape, Python and dependency versions, database version, machine specifications, batch size and relevant configuration.

Run multiple iterations and report the median (and preferably a spread such as p95 for repeated runs). Compare implementations using identical data and correctness checks.

**Important:** validation time is not database insertion time. Never combine or relabel stage timings in a way that implies a faster end-to-end import than was actually measured.

Only synthetic data belongs in this repository.
