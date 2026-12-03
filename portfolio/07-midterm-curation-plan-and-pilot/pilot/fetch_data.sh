#!/usr/bin/env bash
# Downloads the raw inputs used by pilot.py into data_raw/
set -euo pipefail
mkdir -p data_raw && cd data_raw
T=https://raw.githubusercontent.com/rfordatascience/tidytuesday/main/data/2024/2024-09-03
for f in stackoverflow_survey_single_response.csv qname_levels_single_response_crosswalk.csv stackoverflow_survey_questions.csv; do
  curl -fsSL -o "so_$f" "$T/$f"
done
curl -fsSL -o gh_developers.csv https://raw.githubusercontent.com/github/innovationgraph/main/data/developers.csv
echo "Downloaded:"; ls -l
