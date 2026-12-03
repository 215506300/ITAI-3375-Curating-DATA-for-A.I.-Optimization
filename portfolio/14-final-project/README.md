# Final Project — Curated Dataset and Documentation

The capstone: taking responsibility for a dataset end to end — deciding what it should contain, building it,
proving it is fit for purpose, documenting it for a stranger, and stating the rules under which it may be used.

## Contents
- **[blueprint/](./blueprint)** — the week-13 plan that this project was built on (submitted three weeks early so
  problems surfaced while there was time to fix them).
- **[curated-dataset-package/](./curated-dataset-package)** — the full deliverable: the curated dataset, the
  runnable pipeline notebook, the data sheet, the validation record, and the governance plan. It has its own
  detailed `README.md`.

## What this is
A complete, documented curation of the **Palmer Penguins** dataset, producing a validated, traceable
**342-record** dataset suitable for an introductory species-classification task.

## What was validated (with counts)
342 curated records from 344 source rows; 2 records dropped (each with a recorded reason in `dropped_records.csv`);
9 records retain an unknown `sex`; 0 range or category violations after processing; coverage reported across
species, island, sex and year. The data sheet names unsuitable uses and records what could not be determined;
the governance plan maps regulation, assigns roles, and includes a short incident procedure.

## Reflection
This is the piece to show an employer: it pulls the whole term together — the five checks (Module 03), the data
sheet (Module 04), the quality audit and equity checks (Module 05), the pipeline (Module 06), and the governance
plan (Module 12) — into one coherent package. The scope was kept deliberately small so it could be finished and
proven rather than left half-built.
