# Lab 11 — Generate and Evaluate a Synthetic Dataset

**Module:** 11 · Synthetic Data

## What this is
A synthetic dataset generated to fill a named gap — too few **low-income respondents** (income ≤ 7) in the
ANES-1996 survey — using a Gaussian copula fit on the 109 real low-income rows, producing 300 synthetic rows,
then evaluated against those 109 real rows on coverage, quality, bias, privacy and downstream utility.

## What was found (with counts)
**Judgment: No, not as generated.** Coverage and one-way marginals are excellent, but: a deterministic
constraint (`logpopul = log(popul+0.1)`) is violated in **240/300 rows (80%)**; the strongest predictive
signal collapses (PID~vote +0.76 → +0.49; income~vote +0.20 → +0.03); **112/300 rows (37.3%)** sit closer to a
specific real respondent than real respondents sit to each other (memorisation — synthetic ≠ private); and
augmenting the classifier *lowered* low-income accuracy (0.946 → 0.919).

## Files
- `Lab-11-Synthetic-Data-Report.pdf`
- `synthetic_lowincome_sample.csv` — the 300 generated rows

## Reflection
The whole reason the cell mattered — the income→vote signal — was almost erased by the generator, and the
utility test confirmed the augmentation slightly *harmed* the target group. The report's own fix list (model
the deterministic pair explicitly, use a conditional synthesiser, add a privacy filter, or just collect ~100
more real rows) is the honest next step.
