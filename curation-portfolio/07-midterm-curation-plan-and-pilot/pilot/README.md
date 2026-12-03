# Midterm Pilot — Stack Overflow survey coverage vs GitHub developer counts

This is the runnable pilot for the midterm. It reproduces the coverage audit end to end.

## Files
- `pilot.py` — ingest, clean, join, and produce the coverage table
- `make_chart.py` — builds the coverage chart from the pilot output
- `fetch_data.sh` — re-downloads the raw inputs so the run can be repeated
- `data_raw/` — the raw inputs as downloaded (with checksums recorded by the pilot)
- `output/` — the cleaned survey file, the per-economy coverage table, exclusion log, run log, and chart
- `README.md` — this file

## How to run
See the planning document (Section 3, Ingest/Processing) for the exact steps. The pilot writes a SHA-256
checksum and byte count for each input to `run_log.json` on every run, so upstream changes are detectable.

## What it reports
Per-economy survey coverage relative to the median, the 48 zero-coverage economies, and the three data traps
it fixes (Namibia's `NA` code read as missing, the EU aggregate row, and country-name mismatches).
