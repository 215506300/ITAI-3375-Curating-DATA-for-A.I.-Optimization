# data

The curated dataset and its supporting data files.

- `penguins_curated.csv` — the curated dataset (342 records, 11 fields), the main deliverable
- `penguins_curated.xlsx` — the same dataset as Excel (sheets: curated_dataset, schema, dropped_records)
- `penguins_raw_source.csv` — the unchanged source snapshot (344 records), kept so every transformation can be rechecked
- `dropped_records.csv` — the 2 records removed during curation, each with a recorded reason
- `schema.md` — field definitions and allowed values for the curated dataset
- `validation_summary.json` — machine-readable validation results (row counts, coverage, range/category checks)

See `schema.md` for exact field definitions, and the package `README.md` one level up for how the dataset was produced.
