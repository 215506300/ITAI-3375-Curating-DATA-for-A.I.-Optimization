# Lab 07 — Audit an Instruction or Preference Dataset

**Module:** 07 · Instruction and Preference Data

## What this is
An adoption audit of the **HH-RLHF** preference dataset (160,800 pairs), structured around the five adoption
questions (license for training and derived works, response quality, coverage, and the recommendation).

## What was found (with counts)
**Recommendation: ADOPT for reward-model training, DECLINE as supervised fine-tuning data.** The MIT license
permits commercial training and derived works. In 50 hand-reviewed pairs, the preference label was wrong in 5
(10%) — usable for a reward model — but 21 of 50 "chosen" replies were themselves poor (11 with factual errors),
so they must not be imitated as model answers. Adoption is conditioned on removing 1,676 broken pairs and on
legal sign-off for two license-scope gaps.

## Files
- `Lab-07-HH-RLHF-Audit.pdf`

## Reflection
The lab forces the distinction between *which reply was preferred* and *which reply was correct* — HH-RLHF
records the first, not the second. That is why it is fit for one training use and unfit for another, and why a
single blanket verdict would have been wrong.
