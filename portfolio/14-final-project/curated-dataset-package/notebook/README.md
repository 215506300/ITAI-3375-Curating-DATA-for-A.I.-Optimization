# notebook

`curation_pipeline.ipynb` — the runnable pipeline that produces the curated dataset, from source through
processing to output. It runs top to bottom in one notebook session (it loads the `palmerpenguins` package or
falls back to `../data/penguins_raw_source.csv`), records what failed as well as what worked, and writes its
outputs to `../data/` and `../figures/`. Every output record is traceable back to its source row.
