# Lab 06 — Build a Small Extraction Pipeline

**Module:** 06 · Extraction Pipelines

## What this is
A pipeline that ingests a folder of 14 mixed-format job postings (.txt, .md, .html, .pdf, plus an empty file,
a Latin-1 file, a duplicate and a file hidden in a subfolder) and produces a structured CSV where every record
carries a path back to its source file and a confidence flag.

## What was found (with counts)
Measured against hand-checked truth for all 12 readable files (60 field values): **70% field accuracy raw,
77% after cleaning rules**; only 3 of 12 files fully correct raw, 5 of 12 after cleaning. The extraction code
reported **0 failures**, but 11 real failures were found by separate checks and recorded by hand in
`failures.json`. The output is explicitly marked **DRAFT — needs review**, not finished data.

## Files
- `Lab-06-Extraction-Pipeline.ipynb` — the runnable pipeline
- `curated_output.csv` — the structured output (with confidence and review flags)
- `Lab-06-Transformation-Record.docx` — what went in, what came out, what was discarded, what failed

## Reflection
The honest core of this lab is the gap between what the code *reported* (0 failures) and what actually
happened (a PDF read as junk, a subfolder never seen, an empty file turned into a blank row). Presenting the
output as a draft rather than finished data is the professional stance the module teaches.
