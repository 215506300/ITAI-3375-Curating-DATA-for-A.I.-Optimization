# Final Project — Package Note

This folder is the complete, self-contained final-project deliverable exactly as submitted. It has its own
top-level `README.md` (read that first) describing every file, how to run the notebook, and the data source and
license (Palmer Penguins, CC0 1.0).

Package contents at a glance:
- `data/` — the curated dataset (`penguins_curated.csv` / `.xlsx`), the unchanged source snapshot
  (`penguins_raw_source.csv`), the 2 dropped records with reasons (`dropped_records.csv`), the schema
  (`schema.md`), and machine-readable validation results (`validation_summary.json`)
- `notebook/` — the runnable curation pipeline (`curation_pipeline.ipynb`), source → processing → output
- `docs/` — the data sheet, validation record, governance plan, and non-technical write-up
- `requirements.txt` — packages needed to run the notebook

> This note is added by the portfolio build only to orient a reader who lands in this subfolder; the authoritative
> description is the package's own `README.md`.
