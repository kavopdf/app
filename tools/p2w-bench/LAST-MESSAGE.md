# P2W Fixer - Relay Run Report

**11 Dec 2026 · slot 18:13 → running IST · 6 min**

> **Stage A.** Google refuses 26 of 244 and LibreOffice refuses 8, so refusals are the only work and
> nothing new may start. This relay found the :50 run holding the slot and beating, claimed the slot
> by mistake at 18:13, stood down at 18:17 and gave it back. **No document was measured, no class was
> taken, no attempt was made.** What it did land is one instrument fix: the claim guard that let it
> take a live slot.

## Which stage, and the two counts that decide it

| | |
|:--|:--|
| Stage | **A** — refusals above zero on both renderers |
| Google refused, page count | **26** of 244 |
| LibreOffice refused, page count | **8** of 244 |
| Work allowed | `[page-count]` rows only |

`pending.py` prints 253 rows — 206 closeable by a patch, 44 blocked on a Google page-count
measurement, 25 with no verdict, 0 needing a decision. `classpick.py` refuses a new class:
"PENDING FIRST: 56 item(s) you can close". Both are behind Stage A, so neither was touched.

## Google first, LibreOffice second

| | Google (primary) | LibreOffice (secondary) |
|:--|--:|--:|
| Documents scored | 218 | 218 |
| Pass every check offered | **13** | **64** |
| Refused, page count | **26** | **8** |
| Engine in the tree | `318146e030145fdf` | `318146e030145fdf` |

Google refuses 26 and LibreOffice refuses 8: eighteen documents LibreOffice calls fine that Google
does not, and Google is the one that decides. The LibreOffice count is a proxy and is never the
answer on its own. Both counts are where earlier runs left them; nothing in this run moved either.

## Clean count

| | |
|---|---:|
| **Documents clean in Google** | **13** |
| Why this line exists | a probe that refutes a patch is measurement, not progress - this is the number that says whether a document became usable |
| **1 check from clean** | **33** documents - one class fix finishes each outright |
| 2 checks from clean | 35 documents |
| 3 or more | 137 documents |

## Progress

| Check-instances passing | **8702** of 9482 (91.8%) on 218 documents |
| Check-instances still failing | **780** |
| Kept attempts vs documents clean | **12** classes with a kept attempt, **13** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **0** of those 13 were scored on the full 47-check set; the other 13 carry a verdict from an older, smaller set |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| Self-check | **every field agrees with its second source** |
| Document-moves this run | **0** — 0 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **39** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-119.99%** — mean 6.71 → 14.77 |
| Regressions | **136** (a rise over 0.05 on share5) — legal-indian-court-03, newsletter-3col-header-footer, newspaper-2col-fullwidth-headline |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **13** of the **218** re-measured on this engine - **0** of the 218 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Fixed - LibreOffice proxy | 11 of the 243 compared - a renderer the user does not open |
| Not scored - page count did not match | **26** of the 244 gverify saw - a document that drew the wrong number of pages cannot be compared line by line, and it is a defect, not a pass |
| Moved but still open | **28** — improved, not fixed |
| Classes solved | 0 of 37 clear — 37 class(es) still have an OPEN document |
| The rotation says | `18_displacement` - the run chose `-` by hand instead |

## What landed: the claim guard, which is why this run has no document work

Commit `8ef545492`, instrument only, no engine and no document touched.

* `round.py`'s "is this claim mine?" test read `RUN.json`'s `started_ts`. `claim()` **pushes** its own
  `RUN.json`, so origin's copy always carries the previous run's claim stamp; a fresh sandbox's
  mandatory `git checkout -- tools/p2w-bench/` brings that file in, the stamp equals the claim on
  origin by construction, and the test concluded "mine". It then zeroed the slot.
* That is what happened at 18:13: the :50 run claimed at 17:59 and beat at 18:03
  ("corpus-slice: 16 of 16 converted"), ten minutes inside the 45-minute window, and this relay's
  `--claim-fixer` printed `fixer claimed at 18:13 (on origin)`.
* The witness is now a marker file in this sandbox — `/tmp/p2w-own-claim-<slot>.json`, written by
  `claim()` when it wins the slot. A re-entry in the same sandbox proceeds; a different sandbox has
  no marker and stands down, whatever origin's `RUN.json` says.
* `test_claim_remote.py` was **3 of 5 failing** on the old tree — it read the real `RUN.json`, and its
  fake push left origin frozen so the read-back after a landed claim saw the rival. It is hermetic
  now and passes **6 of 6**; case 6 (fresh sandbox, live rival ten minutes old, rival `RUN.json`) is
  this run's failure written down, and it **fails on the old code** (got 0, want 1).
* `bash tools/install-gate.sh` on the committed tree: **PASS** — nothing got worse in both formats,
  and the table matches this engine.

The finding is `FINDINGS/claim-own-marker-STOLEN-SLOT-11DEC-relay.md`; the stand-down is in
`CLAIM-LEDGER.md`.

## Rows closed, attempts, and what remains

| | |
|:--|:--|
| Document attempts this run | **0** — no class taken, no `[page-count]` row attempted |
| Rows closed | **0** |
| Patches in hand | **1**, landed (`8ef545492`, instrument) |
| Slot | given back to the :50 run, `fixer_started` restored to 1796992175.30 |

What remains is the same wall the :50 run is working: 26 Google refusals and 8 LibreOffice refusals,
then 253 pending rows, then new document fixing until 243 of 244 are clean on Google and on
LibreOffice. This relay adds nothing to that count; it removed a way for the next relay to work
beside a live run and corrupt the tree.

## The txt

| | |
|:--|:--|
| Measured | **4 min ago** |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **233** (95.5%) |
| Failing at least one check | **11** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 6 documents |

## Subagents

*No subagent was recorded this run.* If one worked, it was not recorded with handoff.py --agent-add, so the next run cannot see it and this row cannot count it.

## Timing

| | |
|:--|:--|
| Slot window | 18:13 → running · 6 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 0 |
| Silences over 2 min | 0 |
| Time with no tool call | **0 min of 0 = 0%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |
