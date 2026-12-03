# Lab 12 — Build a Governance and Compliance Plan

**Module:** 12 · Governance and Compliance

## What this is
A governance plan for **"TalentSift"**, a hypothetical in-house AI hiring system at a US retailer with an
Irish hub. It covers the data and the people in it, a regulatory mapping, named roles with decision rights,
audit checkpoints across the lifecycle, and an incident-response procedure.

## What was found / how it is built
The regulatory mapping reasons **from what is in the data and who the people are** — Title VII/ADEA/ADA (age
via DOB, disability via accommodation data), NYC Local Law 144, Illinois BIPA (video biometrics), the Colorado
AI Act, GDPR (the Irish hub, special-category data), and the EU AI Act (emotion recognition excluded by design).
Each role is a single accountable individual with a stated decision right *and* a separation-of-duties limit.
The incident procedure is six steps with clocks (e.g. GDPR breach notification ≤ 72h), deliberately kept to
two minutes' reading. Unresolved gaps (e.g. whether FCRA applies, whether MIT-style "software" terms cover data)
are named and assigned to an escalation owner rather than guessed.

## Files
- `Lab-12-Governance-Plan.docx`

## Reflection
Identifying the questions you cannot resolve — and naming who should resolve them — is treated as professional,
not as a gap. The incident procedure is written to be read during an incident, not filed and forgotten.
