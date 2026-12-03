# Midterm — Curation Plan and Pilot

**Course position:** halfway point, drawing on Modules 01–09.

## What this is
A full planning document plus a **working pilot that runs on real data**, asking: *who does the Stack
Overflow Developer Survey actually speak for?* It joins 56,592 cleaned survey responses to GitHub's count of
developers per economy to measure how uneven the survey's country coverage is.

## What was found (with counts)
Coverage is very uneven: **Ukraine is represented at 4.37× the median rate, China at 0.09×**, and 48 economies
with at least 100 GitHub developers have zero survey respondents. A 50-record hand read found problems in 16
records (32%), two of a kind the automated rules had missed. The main governance finding is a licensing conflict:
the survey's original Open Database License requires share-alike, but the copy used is labelled CC0 — documented
and escalated rather than resolved.

## Contents
- `Midterm-Planning-Document.docx` / `.pdf` — the six-section plan (problem framing, dataset selection,
  lifecycle, quality audit, governance, responsible practice)
- `Midterm-Slides.pptx` — the presentation
- **[pilot/](./pilot)** — the runnable pilot: `pilot.py`, `make_chart.py`, `fetch_data.sh`, raw inputs and
  outputs, and its own README

## Reflection
This was the rehearsal for the final project, and the audit-before-build order paid off: the hand read changed
the pilot (two new cleaning rules for monthly-salary and currency-mismatch cases). The honest limits — the
official survey files could not be downloaded from the working environment, so a derivative copy was used — are
documented rather than hidden.
