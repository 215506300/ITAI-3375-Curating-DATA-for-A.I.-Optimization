# Lab 08 — Build and Evaluate a Small Knowledge Base

**Module:** 08 · Knowledge Bases and Retrieval

## What this is
A BM25 retrieval knowledge base over **8 Python Enhancement Proposals** (43,288 words), comparing two chunking
approaches (fixed 150-word windows vs. one chunk per document section) across two evaluation rounds. The 23
evaluation questions — including 5 whose answer is deliberately absent — were written and timestamped *before*
the documents were downloaded.

## What was found (with counts)
Section chunking beat fixed windows (right passage in the top 3 for **14 of 18** answerable questions vs 12).
But retrieval was not the main weakness: only **7 of 18** final answers were correct, because the answer step
often picked the wrong sentence from a correct passage. Every failure is assigned to one of four causes
(not-in-documents, chunking, retrieval, answer step) — the answer step was the largest source (7 of 11). All 5
absent-answer questions got a confident answer, and no score threshold could separate them from real questions.

## Files
- `Lab-08-Knowledge-Base.pdf`

## Reflection
Judging only the final answers would have hidden the real problem — in 7 of 11 failures the right passage *had*
been retrieved. Reading what was retrieved, not just what was answered, is the lesson. The honest limit:
embedding-based retrieval could not be tested because the models could not be downloaded.
