# 21 Dec relay (:10) — slot 04:04 → running IST · 20 min — stood down, the :50 run is alive

Stage B is the live stage: Google refused **0** and LibreOffice refused **0**, so Stage A is met; pending is **186**, so the pending list is the work. The slot is held by a live run, so this relay released nothing and took nothing.

The slot: the :50 run claimed at 04:04, last beacon beat 04:09 (committed on `beacon-fixer`), doing `row1 14_stamp: measuring rung=0 experiment`, and it landed a commit at 04:11 (`9ea168e67 attempt: regression:14_stamp_chars_positioned_td -> lead`). That beat is well inside `CLAIM_STALE_MIN`, so the slot is live, not stale. No force release, no claim, no work beside it.

Refusals and clean counts, read live from the tools: Google 0 refused; 235 documents measured on the engine in the tree, **13** of them passing every check offered. LibreOffice 0 of 244 refused. Pending 186 rows — 157 closeable by a patch, 29 with no verdict.

This run's own numbers: patches in hand 0, rows closed 0, attempts 0 — the slot belongs to the :50 run. Nothing was committed by this run except this message.

## The txt

| | |
|:--|:--|
| Measured | **2026-12-21 02:35** |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **233** (95.5%) |
| Failing at least one check | **11** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 6 documents |

## Timing

| | |
|:--|:--|
| Slot window | 04:04 → running · 20 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 40 |
| Longest silence | **5.6 min** — from 04:11:22, after `pending.py: reading the pending gate` |
| Silences over 2 min | 4 |
| Time with no tool call | **15 min of 19 = 80%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |

### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **12 min** | `##############` |
| measure or build - a conversion, screen or compile writes no beacon | **5 min** | `######` |
| other - not attributed to a tool | **1 min** | `##` |

The unattributed row is 2 distinct beat(s) that matched no phase. They said:

- `fixer: dead claim cleared by a new claim - ran 55 min, last heartbeat`
- `row1 14_stamp: measuring rung=0 experiment`

**What remains:** the 186 pending rows in `pending.py`'s own order, then Stage C until 243 of 244 are clean on Google and on LibreOffice. The :50 run is on row 1 and keeps the slot until it releases it.
