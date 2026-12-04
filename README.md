# CAIN-42 — Sonnet vs local DSL on the same 150 ARC tasks

**AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL**

**Descriptive, not a benchmark.** The Sonnet arm was credit-blocked (82/150 never ran) and 26 of 68 answers were truncated, so this does not rank a model against a DSL.

| Arm | Attempted | Valid answers | Solved | Spend |
|---|---:|---:|---:|---:|
| Claude Sonnet 5.5 | 150 | 34 parseable | **0** | $1.61 |
| E280 object-centric DSL | 150 | 150 | **4** | $0.00 |

Paired on the 34 tasks Sonnet answered parseably: E280 solves **1** (see `RESULT.json`), so the difference is 1–4 tasks, not a decisive gap.

## What this supports

- The **deterministic DSL produced a valid answer on every one of the 150 tasks**; the raw model did not, because of truncation and credit exhaustion.
- A local, $0 system can beat a raw frontier call on a **small subset** when the harness is broken — which is a statement about harnesses, not intelligence.

## What it does not support

- "CAIN beats Claude on ARC." The model arm is invalid for ranking: 82 tasks never ran, 26 answers truncated, only 34 usable.
- Any AGI/RSI claim. The DSL solves 4/150 (2.7%) on this subset; E280 solves 10/400 (2.5%) on the full set.

## Files

`sonnet_rows.jsonl`, `e280_subset.json`, `SUBSET.json`, `RESULT.json`; `verify_offline.py` checks the counts and refuses a benchmark interpretation.

**AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL.**
