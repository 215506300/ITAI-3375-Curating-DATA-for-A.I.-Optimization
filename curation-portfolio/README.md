# Data Curation Portfolio — Maira Tanweer

**Course:** ITAI 3375 · Curating Data for AI Optimization · Houston Community College
**Author:** Maira Tanweer

## What this repository is

This is a portfolio of data-curation work built over one term. Each item is a real
artifact — a brief, an audit, a pipeline, a data sheet, a governance plan — written to
be picked up and used by someone who was not in the class. The work is about *judgment*:
deciding whether data can be trusted and used, documenting what is wrong with it, and
stating the rules under which it may be used. Tool names age; a documented decision does not.

If you are an employer or reviewer, the final project and the midterm are the two pieces
that show end-to-end responsibility for a dataset. Start there.

## Where to start

1. **[14 · Final Project](./14-final-project)** — a complete, documented curated dataset
   (Palmer Penguins, 342 records) with notebook, data sheet, validation record and governance plan.
2. **[07 · Midterm](./07-midterm-curation-plan-and-pilot)** — a curation plan plus a working
   pilot that audited Stack Overflow survey coverage against GitHub developer counts.
3. The module folders below — the labs and assignments that built up to those two.

## How this is organized

The top level is tiered **by course module** (the sequence a stranger can follow), and inside
each module the work is split **by piece** — one subfolder per lab or assignment. Every folder
and subfolder has its own `README.md` describing what the artifact is, the decision it documents,
what was found (with counts), and an honest note on what it did not resolve.

| # | Module | Work inside |
|---|--------|-------------|
| 01 | [Curator role and workplace](./01-curator-role-and-workplace) | Assignment 01 (industry brief) · Lab 01 (job-market profile) |
| 02 | [FAIR and strategic data](./02-fair-and-strategic-data) | Assignment 02 (FAIR vs open memo) · Lab 02 (dataset as business asset) |
| 03 | [The AI data landscape](./03-ai-data-landscape) | Assignment 03 (license detective) · Lab 03 (compare three repositories) |
| 04 | [Data sheets and lifecycle](./04-datasheets-and-lifecycle) | Lab 04 (full data sheet) |
| 05 | [Data quality audits](./05-data-quality-audits) | Lab 05 (seven-dimension quality audit) |
| 06 | [Extraction pipelines](./06-extraction-pipelines) | Lab 06 (small extraction pipeline) |
| 07 | [Midterm: plan and pilot](./07-midterm-curation-plan-and-pilot) | Planning document + runnable pilot + slides |
| 08 | [Instruction and preference data](./08-instruction-and-preference-data) | Lab 07 (HH-RLHF adoption audit) |
| 09 | [Knowledge bases and retrieval](./09-knowledge-bases-and-retrieval) | Lab 08 (small retrieval knowledge base) |
| 10 | [Labeling pipelines](./10-labeling-pipelines) | Lab 09 (labeling pipeline design + cost) |
| 11 | [Synthetic data](./11-synthetic-data) | Lab 11 (generate and evaluate synthetic data) |
| 12 | [Governance and compliance](./12-governance-and-compliance) | Lab 12 (governance and compliance plan) |
| 13 | [Cost and the business case](./13-cost-and-business-case) | Lab 13 (cost model + brief) · Assignment 13 (budget-reduction memo) |
| 14 | [Final Project](./14-final-project) | Blueprint + full curated dataset package |

> The folder numbers are a reading sequence for this portfolio. Each folder's README names the
> exact course module it maps to. (The course had no Lab 10; synthetic data is Lab 11, kept under its
> own number.)

## A note on the reflections

Each folder README ends with a short **Reflection**. These are drawn from the honest self-critique
already written into each submission (the failure reports, the "what I could not determine" and
"what I would change" sections). Read them, and edit them into your own voice before this is graded —
on the portfolio rubric, reflection is weighted heavily, and a reflection that sounds like you is the point.

## Reading the files

Most artifacts are Word or PDF documents; a few are Jupyter notebooks (`.ipynb`), spreadsheets
(`.xlsx`), or CSVs. The notebooks were run top to bottom before submission and include their outputs.
