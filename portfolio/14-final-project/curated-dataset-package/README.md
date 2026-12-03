# Final Project: Curated Palmer Penguins Dataset

Author: Maira Tanweer (solo) | ITAI 3375 Curating Data for AI Optimization

## What this is
A small, fully documented curation project. It takes the public Palmer Penguins
measurements and produces a validated, traceable dataset (342 records) suitable for
an introductory species-classification task, with full supporting documentation.

## Package contents
- `data/penguins_curated.csv` : the curated dataset (342 records, 11 fields)
- `data/penguins_curated.xlsx` : the same dataset as Excel (sheets: curated_dataset, schema, dropped_records)
- `data/penguins_raw_source.csv` : the unchanged source snapshot (344 records)
- `data/dropped_records.csv` : the 2 records removed, each with a reason
- `data/schema.md` : field definitions and allowed values
- `data/validation_summary.json` : machine-readable validation results
- `notebook/curation_pipeline.ipynb` : the runnable pipeline (source to output)
- `figures/` : the two figures (class balance, body-mass separability)
- `docs/Data_Sheet.docx` : Module 04 data sheet
- `docs/Validation_Record.docx` : validation evidence with counts
- `docs/Governance_Plan.docx` : Module 12 governance plan
- `docs/Write_Up.docx` : short, non-technical summary

## How to run the notebook
Requires Python 3 with the packages in `requirements.txt`.

    pip install -r requirements.txt
    jupyter nbconvert --to notebook --execute notebook/curation_pipeline.ipynb

Or open the notebook and choose Run All. It loads the source from the `palmerpenguins`
package, or falls back to `data/penguins_raw_source.csv` if the package is not installed,
and writes its outputs to `data/` and `figures/`. It runs top to bottom with no errors.

## Data source and license
Palmer Penguins (Horst, Hill and Gorman, 2020), collected by Dr. Kristen Gorman and the
Palmer Station, Antarctica LTER. License: CC0 1.0 (No Rights Reserved), under the Palmer
Station LTER Data Policy and the LTER Data Access Policy for Type I data.

## Deliverables map
| Deliverable | File |
| --- | --- |
| The curated dataset | data/penguins_curated.csv (+ .xlsx, schema.md, dropped_records.csv) |
| The supporting notebook | notebook/curation_pipeline.ipynb |
| The data sheet | docs/Data_Sheet.docx |
| The validation record | docs/Validation_Record.docx |
| The governance plan | docs/Governance_Plan.docx |
| The short write-up | docs/Write_Up.docx |
