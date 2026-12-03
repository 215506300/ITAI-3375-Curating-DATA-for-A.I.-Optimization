# data_raw

The raw inputs for the midterm pilot, kept byte-for-byte as downloaded (the pilot records a SHA-256 checksum
and byte count for each on every run):
- `so_stackoverflow_survey_single_response.csv` — Stack Overflow 2024 survey (single-response file, TidyTuesday release)
- `so_stackoverflow_survey_questions.csv` / `so_qname_levels_single_response_crosswalk.csv` — question text and code labels
- `gh_developers.csv` — GitHub Innovation Graph developer counts by economy

Re-download with `../fetch_data.sh`. The derived/cleaned output is regenerated from these by `../pilot.py`; these
files are never edited by hand.
