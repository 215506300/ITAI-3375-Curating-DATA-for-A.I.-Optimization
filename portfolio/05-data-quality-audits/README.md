# Module 05 — Data Quality Audits

Most documented AI harms trace back to a data-quality decision, not a modelling error. This module runs a
full audit across seven dimensions and produces a prioritised remediation plan.

## Contents
- **[lab-05-quality-audit](./lab-05-quality-audit)** — a seven-dimension quality audit of the Palmer Penguins
  dataset, as a run notebook and a written report.

## Reflection
The audit is run both by code *and* by hand, because the two catch different things — a naive automated
range check would flag real small penguins as errors that a per-species check clears.
