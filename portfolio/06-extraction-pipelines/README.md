# Module 06 — Extraction Pipelines

Most of what an organisation holds sits in files nobody can query. This module builds a small pipeline that
turns a folder of mixed unstructured files into a structured, documented, traceable dataset — and reports
honestly how well it worked.

## Contents
- **[lab-06-extraction-pipeline](./lab-06-extraction-pipeline)** — the pipeline notebook, its CSV output, and
  a transformation record.

## Reflection
The central lesson: "zero reported failures" is not "zero problems." The pipeline logged 0 crashes while
quietly mishandling a PDF, an empty file, a subfolder, and a Latin-1 file.
