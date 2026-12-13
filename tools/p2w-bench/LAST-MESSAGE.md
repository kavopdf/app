# Relay, 13 Dec 20:11 IST - the slot is live, this run stood down and took no work

13 Dec 2026 · slot 18:55 → running IST · 1h 20m

**Stage A. Nothing was taken, because another run is holding the slot and beating.**

`round.py --claim-fixer` answered *"fixer busy - last activity 13 min ago (stale after 45 min)"*.
That number alone is not proof of life - it is the claim stamp at 20:00:29 read back. The proof is
the beacon: `refs/heads/beacon-fixer` commit `62ffec8`, **"beacon: fixer beat at 20:07"** - four
minutes before this check - and its beat text says what it is doing:

> stage A: measuring newspaper page-count, engine build + LO render loop working

So the slot was not released, not forced, and not re-claimed. OWNERSHIP.md is explicit that two runs
on one tree is how a landed fix gets silently reverted, and the claim at 20:00:29 had already killed
the previous 18:55 claim as dead.

## Where the corpus actually is (read from the tools, not remembered)

Both stores are measured on the engine in the tree, `a8562a56bb5e7cb3`; `gverify.py --matrix` reports
both renderers fully paired on it - Google 228 pairs, LibreOffice 228 pairs, no stale half.

| renderer | measured | clean, every check | refused, page count |
|---|---:|---:|---:|
| **Google - primary** | 244 | **13** | **16** |
| LibreOffice - secondary | 244 | 66 | 7 |

`gverify.py --report` prints `244 verified | 13 pass every check offered | 215 fail at least one |
16 refused (page count)`. The LibreOffice refusal count of 7 is not printed by that tool; I counted
it over the committed `benchmarks/gverify-lo` store, so read it as counted, not tool-printed.

Stage A is therefore the only legal work - Google refused 16 and LibreOffice refused 7 - and the
`[page-count]` row the live run is on is the right row.

## What this run did

No patch, no attempt, no row closed, no document changed, no engine commit, no slot release. The
only commit this run made is this report. Four minutes went to establishing that the slot is alive,
because taking it would have been the worse error.

## Clean count

| | |
|---|---:|
| **Documents clean in Google** | **13** |
| Why this line exists | a probe that refutes a patch is measurement, not progress - this is the number that says whether a document became usable |
| **1 check from clean** | **32** documents - one class fix finishes each outright |
| 2 checks from clean | 41 documents |
| 3 or more | 142 documents |

## Progress

| Check-instances passing | **9117** of 9932 (91.8%) on 228 documents |
| Check-instances still failing | **815** |
| Kept attempts vs documents clean | **13** classes with a kept attempt, **13** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **0** of those 13 were scored on the full 47-check set; the other 13 carry a verdict from an older, smaller set |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| **Self-check** | **5 disagreement(s)** - kept change: 1 code commit(s) in this window, first: claim: fixer takes the slot vs ATTEMPTS.json has no kept record in the window - the next run will read the class as parked and never find this change; .txt age: measured 12.9 h ago vs nothing re-measures it on a schedule; restamped rows: 239 rows carry restamp_at vs those verdicts are inherited, not measured on the engine in the tree |
| Document-moves this run | **0** — 1 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **41** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-118.41%** — mean 6.71 → 14.66 |
| Regressions | **136** (a rise over 0.05 on share5) — legal-indian-court-03, newsletter-3col-header-footer, newspaper-2col-fullwidth-headline |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **13** of the **228** re-measured on this engine - **0** of the 228 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Fixed - LibreOffice proxy | 11 of the 243 compared - a renderer the user does not open |
| Not scored - page count did not match | **16** of the 244 gverify saw - a document that drew the wrong number of pages cannot be compared line by line, and it is a defect, not a pass |
| Moved but still open | **30** — improved, not fixed |
| Classes solved | 0 of 37 clear — 37 class(es) still have an OPEN document |
| The rotation says | `18_displacement` - the run chose `-` by hand instead |

## The txt

| | |
|:--|:--|
| Measured | **12.9 h ago** - nothing re-measures this on a schedule; run `txt_gate.py --score 60` |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **233** (95.5%) |
| Failing at least one check | **11** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 6 documents |

## Timing

| | |
|:--|:--|
| Slot window | 18:55 → running · 1h 19m |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 58 |
| Longest silence | **37.2 min** — from 19:35:18, after `corpus-slice: 5 of 5 converted` |
| Silences over 2 min | 4 |
| Time with no tool call | **73 min of 79 = 93%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **3 min** | `#` |
| build - compiling the engine | **3 min** | `#` |
| fix - diagnose and change the engine | **3 min** | `#` |
| measure or build - a conversion, screen or compile writes no beacon | **1h 10m** | `###################` |

---

*Slot held by another run. Numbers above are the tools' own output on engine a8562a56bb5e7cb3, read
at 20:15 IST; the two refusal counts are the ones that decide the stage, and neither is zero.*
