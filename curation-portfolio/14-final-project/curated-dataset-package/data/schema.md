# Curated dataset schema (penguins_curated.csv)

Grain: one row per measurement of a sampled penguin that has at least one body measurement (342 rows).
A row is a measurement, not a bird: the same bird can appear in more than one row (see note below).

Keys:
- `record_id` is the unique primary key (unique by construction).
- `source_row` maps each row to the 0-based row in `penguins_raw_source.csv` for traceability.
- `individual_id` identifies the bird and is the grouping key for modelling (see note below).

| Column | Type | Observed range / values | Notes |
| --- | --- | --- | --- |
| record_id | string | unique | `study_Nsample_rSOURCEROW`; built because no source key is unique |
| source_row | integer | 0 to 343 | position in the source snapshot; traceability key |
| individual_id | string | 190 distinct | identifies the bird; recurs across years; grouping key for train/test splits |
| species | string | Adelie, Chinstrap, Gentoo | normalised from inconsistent raw names |
| species_scientific | string | Pygoscelis adeliae / antarctica / papua | kept for provenance |
| island | string | Biscoe, Dream, Torgersen | |
| bill_length_mm | float | 32.1 to 59.6 | from raw "Culmen Length (mm)" |
| bill_depth_mm | float | 13.1 to 21.5 | from raw "Culmen Depth (mm)" |
| flipper_length_mm | float | 172 to 231 | from raw "Flipper Length (mm)" |
| body_mass_g | float | 2700 to 6300 | from raw "Body Mass (g)" |
| sex | string | male, female, unknown | missing recorded as unknown |
| year | integer | 2007, 2008, 2009 | derived from raw "Date Egg" |

The "Observed range / values" column reports what is present in the data. It is not the validation rule.
Validation uses wider, independent biological-plausibility bounds (bill length 25 to 65, bill depth 12
to 24, flipper length 160 to 250, body mass 2000 to 7000); those bounds and their results are in the
Validation Record.

Records are not independent. There are 190 distinct birds across the 342 rows; 113 were measured in more
than one year, so 265 rows (about 78 percent) belong to a bird that appears more than once. A model that
splits the rows at random will put the same bird in both train and test and leak information. Split by
`individual_id` instead.

Why this structure follows the questions: the use case is "can body measurements separate the three
species, and how even is coverage?" The schema keeps the four measurements and the grouping fields
(species, island, sex, year), plus the two identifiers, and drops source columns that answer neither
question.
