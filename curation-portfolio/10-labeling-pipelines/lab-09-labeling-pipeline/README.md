# Lab 09 — Design a Labeling Pipeline

**Module:** 09 · Labeling Pipelines

## What this is
A complete pipeline design for one task: labeling which of two customer-support chatbot replies is more
helpful (A / B / Tie), to train the reward model behind the chatbot. It covers platform category (a managed
vendor workforce, justified against the task), ordered annotation guidelines with edge cases, five QA
checkpoints, and a cost estimate with stated assumptions.

## What was found
The guidelines apply five criteria **in priority order** (correct/safe first, wording last) so two labelers
converge, and define an explicit **"Unsure → send to adjudication"** action distinct from "Tie." The cost model
(8,000 pairs, 100% double-labeling) comes to **\$14,667 total, \$1.83 per item**, with every assumption labelled
as an estimate.

## Files
- `Lab-09-Pipeline-Design.pdf`
- `Lab-09-Labeling-Cost-Sheet.xlsx` — the completed cost sheet (inputs + assumptions)

## Reflection
The single defined uncertainty action is what stops twenty labelers from inventing twenty private habits at
the boundary. The cost estimate is honest that minutes-per-item and the adjudication rate are unverified and
must be measured on the first real batch.
