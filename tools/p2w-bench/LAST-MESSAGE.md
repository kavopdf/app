**08 Dec 2026 · slot 22:20 → running IST · 2h 01m**

**07 Dec relay — the gate was shut at HEAD and is open now; row 1's rise has a commit and a number.**

**The patch in hand.** One: bound the single-line-cell fill rule (`33863086`) by an absolute shortfall instead of a quarter of the row. Full corpus: **24 documents better, 2 worse**. `regress.py --check` refused it on `68_journal_wide_table_spanning` (5.29 → 12.09) and `370_offer_letter` (7.63 → 8.58), so I reverted it and landed the measurement. **Which patch landed: none** — the two commits that landed are the gate repair and the finding.

**What did land.** `d8b3f356` reopened the pre-commit gate, which was refusing *every* commit in this tree: the construct census was recorded on engine `7937e17c` while the tree is `08755fe5`. Reopened on proof, not assertion — both rising documents rebuilt twice on this engine (041122 1451/1451, 305_vaccination_certificate 130/130, byte-identical to the corpus output) and re-marked with that reason on the record. `dc162bc7` landed the row-1 finding.

**Row 1, `360_restaurant_menu`.** Six-checkpoint bisect, each a full engine build and a convert, scored with the repo's own instrument: 34.43 at `7112d766`, `85b8735f`, `9f0a8207`, `aa496ebe`, `ee5a00d6`, `8fb4f503`; **50.18 at `33863086`**. The earlier lead on this row was `8fb4f503` and it is ruled out by measurement. `f6ab6874` reproduces the 15 Nov baseline to the digit, so the row is not a baseline error.

**Why 60 tw was the wrong bound.** The rule fills a one-line cell to its row when the shortfall is under a quarter of the row. Measured shortfalls: 32/38/40 tw on the three documents it was landed for, **77 tw** on 68, **90–98 tw on 360's twenty cells**. 60 tw switches off a raise that is load-bearing on 68; the separating bound is **78–89 tw**, which is attempt 2.

**Agents.** One, recorded in `HANDOFF.json`: the bisect. Its second finding — `41_coloured_headings_white_bg` is `accfd263` (2.16 → 14.14), not the row above it — is on the record for the next run.

# P2W Fixer - Run Report

**08 Dec 2026 · slot 22:20 → running IST · 2h 01m**

> No change was kept this run. The numbers below say what was tried.

## Clean count

| | |
|---|---:|
| **Documents clean in Google** | **0** |
| Why this line exists | a probe that refutes a patch is measurement, not progress - this is the number that says whether a document became usable |
| **1 check from clean** | **4** documents - one class fix finishes each outright |
| 2 checks from clean | 3 documents |
| 3 or more | 46 documents |

## Progress

| Check-instances passing | **2021** of 2275 (88.8%) on 53 documents |
| Check-instances still failing | **254** |
| Kept attempts vs documents clean | **7** classes with a kept attempt, **0** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **0** of those 0 were scored on the full 47-check set; the other 0 carry a verdict from an older, smaller set |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| **Self-check** | **2 disagreement(s)** - subagents: 1 deployed vs no FINDINGS filename carries regrA-02 - the work may be on disk under a topic name, and the next run cannot find it by id; rename it with the id first; charter: FIXER-BRIEF says: today       18 clean of 128 scored in Google;  233 clean of 244 in txt vs the stores say: ['today       0 clean of 53 scored in Google;  233 clean of 244 in txt'] - the charter every run reads first is stale; run charter.py --write |
| Document-moves this run | **0** — 1 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **67** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **+14.13%** — mean 6.71 → 5.77 |
| Regressions | **61** — price-list-2col-dense-right-aligned, salary-slip-factory-wages, 360_restaurant_menu |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **0** of the **53** re-measured on this engine - **0** of the 53 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Fixed - LibreOffice proxy | 25 of the 243 compared - a renderer the user does not open |
| Not scored - page count did not match | **191** of the 244 gverify saw - a document that drew the wrong number of pages cannot be compared line by line, and it is a defect, not a pass |
| Moved but still open | **42** — improved, not fixed |
| Classes solved | 0 of 37 clear — 37 class(es) still have an OPEN document |
| The rotation says | `18_displacement` - the run chose `360_restaurant_menu` by hand instead |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 00:21 | **reverted** | 24/243 | row1 regression:360_restaurant_menu (pending.py row 1 at claim). Bounded the single-line-cell fill rule (33863086) at deficitTw<=60 tw instead of <=1/4 row: 24 documents better, 2 worse; regress.py -- |

## Why nothing moved, in this run's own words

> The patch was in hand and it was measured: bounding `33863086`'s single-line-cell fill by an absolute
> shortfall instead of a quarter of the row makes 24 documents better and 2 worse on the full corpus. It was
> refused by `regress.py --check` on `68_journal_wide_table_spanning` (5.29 -> 12.09) and
> `370_offer_letter` (7.63 -> 8.58), so it was reverted and the measurement was committed instead.
>
> The reason 60 tw was the wrong bound is measured, not guessed: 68's triggered cells are 77 tw short, so a
> 60-tw bound switches off a raise that is load-bearing there, while 360's twenty cells are 90-98 tw short.
> The bound that separates them is 78-89 tw, and that is the next attempt.
>
> The other reason nothing landed is time: the corpus on the pod was rebuilt twice — once on the patched
> engine to measure the attempt, once back on the tree's engine so the gate could pass on the finding — and
> that is about forty minutes of a two-hour slot spent on conversion rather than on code.
>
> Before any of that, the gate was shut at HEAD for every commit in this tree, including reports: the
> construct census was recorded on engine `7937e17c` while the tree is `08755fe5`. That was reopened on
> proof, not on assertion — both rising documents rebuilt twice on this engine and byte-identical to the
> corpus output — and committed as `d8b3f356`.

## The txt

| | |
|:--|:--|
| Measured | **1.4 h ago** |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **233** (95.5%) |
| Failing at least one check | **11** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 6 documents |

## Subagents

| Agent | Sent to find | Deployed | Landed | Took |
|:--|:--|--:|--:|--:|
| `regrA-02` | bisect which commit moved share5 34.43->50.18 and 41 | 22:53 | - | - |

## Timing

| | |
|:--|:--|
| Slot window | 22:20 → running · 2h 01m |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 203 |
| Longest silence | **24.8 min** — from 22:28:47, after `pending.py: reading the pending gate` |
| Silences over 2 min | 10 |
| Time with no tool call | **70 min of 119 = 59%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **10 min** | `##` |
| build - compiling the engine | **23 min** | `####` |
| measure or build - a conversion, screen or compile writes no beacon | **1h 15m** | `##############` |
| record - attempt, handoff, class rows | **0 min** | `#` |
| other - not attributed to a tool | **6 min** | `#` |

The unattributed row is 9 distinct beat(s) that matched no phase. They said:

- `relay: gate unshut on proof (construct re-mark); bisect returned - 41 = accfd263, 360 = 17-27 Nov window`
- `score-slice: slice 1 starting, 243 to go`
- `score-slice: slice 1 starting, 219 to go`
## Best results this round

| Document | Before | After | Change | Google, every applicable check |
|:--|--:|--:|--:|:--|
| `415_inline_images` | 89.04 | 0.00 | -89.04 | 41/42, failing 18_displacement |
| `itr-computation-with-slab-table` | 68.82 | 17.16 | -51.66 | page count did not match |
| `411_nested_xobject_transforms` | 31.05 | 0.00 | -31.05 | 39/42, failing 04_chars_missing, 17_matched_runs |
| `report-2col-table-spanning-both-columns` | 22.58 | 1.18 | -21.40 | page count did not match |
| `two-tables-stacked-with-no-gap` | 17.20 | 0.77 | -16.43 | page count did not match |

## Next run

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 280 item(s) you can close - run pending.py and take them in its order before the class below. GATE IS OPEN (06 Dec 04:24 run): google_safe.py now records the engine in GOOGLE-SAFE-MARK.json and the mark is re-stamped to this tree with its reason on the record; the docx table was re-measured 243/243 on ebbffd9f and measure_gate says READY. regress.py --check PASSES. So an engine change can be committed again for the first time since 04 Dec - convert, measure, commit. Do NOT re-measure the docx corpus unless the engine moves. The 84 regressions against 15 Nov are confirmed real at this engine (worst: table-with-no-header-row +45.97) and are the first item in pending.py.

> **1 item(s) parked** — each carries what was tried and what would re-open it; see the top of `HANDOFF.md`.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*
