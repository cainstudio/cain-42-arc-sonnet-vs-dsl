# CAIN-42 — Sonnet vs local DSL on the same 150 ARC tasks

**AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL**

**Descriptive, not a benchmark.** The Sonnet arm was credit-blocked (82/150 never ran) and 26 of 68 answers were truncated, so this does not establish a full-set ranking.

| Arm | Attempted | Valid answers | Exact | Spend |
|---|---:|---:|---:|---:|
| Claude Sonnet 5.5 | 150 | 34 parseable | **29** | $1.61 |
| E280 object-centric DSL | 150 | 150 | **4** | $0.00 |

- Sonnet on parseable: **29/34 = 85.3%**.
- Sonnet lower bound over attempted: **29/150 = 19.3%** (all 116 unparseable/credit-blocked counted wrong).
- E280 on the same subset: **4/150 = 2.7%**.
- Paired on the 34 parseable tasks: E280 solves **1**, Sonnet solves **29**.

## The honest reading

On the answers it could produce, Sonnet 5.5 is **far better than the local DSL** — 29 exact vs 4. The earlier "0 for Sonnet" was a scoring bug (`len(grid rows)` compared to `len(test pairs)`), corrected in the credit-run repo. The model arm is still **not a full benchmark**: 82 tasks never ran and 26 answers were truncated, so the 19.3% lower bound and the 85.3% parseable rate bracket a wide uncertainty.

## What this does not support

- A full ARC-AGI-1 score. The subset is 150 hash-selected tasks; the full 400 is unmeasured.
- Any AGI/RSI claim. The best full-set result remains E280 **10/400 (2.5%)**; the frontier subset is a separate, partial measurement.

**AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL.**
