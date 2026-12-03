# Lab 05 — Run a Full Quality Audit

**Module:** 05 · Data Quality Audits

## What this is
A quality audit of the **Palmer Penguins** dataset (344 rows × 7 columns) across all seven dimensions
(completeness, uniqueness, validity, consistency, representation, timeliness, traceability), with the four
equity checks and a prioritised remediation plan. Delivered as the run notebook plus a written report with figures.

## What was found (with counts)
`sex` is missing in 11 of 344 rows; 2 rows are blank except for species/island (non-records, to be dropped
rather than imputed); Chinstrap is under-represented (68 vs Adelie 152), and species is nearly perfectly
confounded with island. The remediation plan names an owner and a rough effort for each issue, and explicitly
states what should be **left alone** (biologically real "outlier" penguins; already-clean text formatting).

## Files
- `Lab-05-Quality-Audit.ipynb` — the executed audit notebook
- `Lab-05-Quality-Audit-Report.docx` — the written audit and remediation plan

## Reflection
The strongest finding is methodological: an overall min/max validity check on a multi-species dataset
produces false alarms, which only hand-reading per species reveals. That is the argument for sampling by hand,
not just computing statistics.
