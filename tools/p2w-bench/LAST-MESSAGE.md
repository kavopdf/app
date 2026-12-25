# P2W Fixer - 25 Dec: Stage B, header-footer attempt 4/10 built and measured - Google 45->46 on balance-sheet, refused by the construct ratchet, reverted

# P2W Fixer - Run Report

**25 Dec 2026 · slot 04:56 → running IST · 1h 46m**


## Clean count

| | |
|---|---:|
| **Documents clean in Google (every applicable check)** | **28** |
| **Clean - every check offered, derived by truthnow.py** | **29** of 244 |
| Engine the count describes | f909929be1cbc03c |
| Age of that measurement | 4 min |
| Clean across **all** engines | **28** of 244 - the tree-engine number above plus 0 row(s) still carrying an older engine |
| **Documents clean in LibreOffice** | **75** on the engine in the tree, **75** across all engines, 0 refused |
| Why this line exists | a probe that refutes a patch is measurement, not progress - this is the number that says whether a document became usable |
| **1 check from clean** | **40** documents - one class fix finishes each outright |
| 2 checks from clean | 41 documents |
| 3 or more | 100 documents |

## Progress

| Check-instances passing | **9707** of 10503 (92.4%) on 241 documents |
| Check-instances still failing | **796** |
| Kept attempts vs documents clean | **24** classes with a kept attempt, **28** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **28** of those 28 were scored on the check code in the tree (sha1:a0450d9e7); the other 0 carry a verdict from an older check code |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| **Self-check** | **1 disagreement(s)** - charter: FIXER-BRIEF says: today       28 clean of 212 scored in Google;  240 clean of 244 in txt vs the stores say: ['today       28 clean of 211 scored in Google;  240 clean of 244 in txt'] - the charter every run reads first is stale; run charter.py --write |
| Queued for re-measure | gverify: 3 row(s) on an older engine, queued for re-measure (241 current: 241 by the byte proof, the rest on the engine stamp because the document is not built on this pod); oldest Google verdict 2026-12-23T01:03:17 (48 h ago); gate watermark: 18 of 68 frozen row(s) still open (taken 2026-12-07 17:06) |
| Document-moves this run | **0** — 3 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **32** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-122.72%** — mean 6.71 → 14.95 |
| Regressions | **145** (a rise over 0.05 on share5) — legal-indian-court-03, product-catalogue-code-left-price-right, script-tamil-01 |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **28** of the **241** re-measured on this engine - **2** of the 243 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Who re-measures them | the **:20 gverify** cron, up to 60 documents a run - about **1** run(s) for the 2 outstanding. Until then "fixed" means fixed on an engine that is not this one |
| Fixed - LibreOffice proxy | 10 of the 243 compared - a renderer the user does not open |
| Not scored - page count did not match | **1** of the 244 gverify saw - a document that drew the wrong number of pages cannot be compared line by line, and it is a defect, not a pass |
| Moved but still open | **22** — improved, not fixed |
| Classes solved | 0 of 36 clear — 36 class(es) still have an OPEN document |
| The rotation says | `18_displacement` - the run chose `-` by hand instead |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 05:10 | **reverted** | None/None | probe live key |
| 05:14 | **reverted** | None/None | ATTEMPT 8/10 (25 Dec) - THE RE-KEYED GROUP ROW NOW COUNTS ITS OLD TALLY. Change: skip.py gains GROUP_KINDS/sibling_keys/attempts_for and cmd_attempt+cmd_status use the sum over the group's two tier keys; pending.py _apply_skip's spent-rule uses the same function. Measured: defect-group-big:header-fo |
| 06:39 | **reverted** | None/None | ATTEMPT 3/10 (25 Dec, this run) - THE BAND-FLOOR CAP WITH THE OVERRUN TERM: THE OVERRUN TERM DOES NOT BIND AND THE CONSTRUCT MARK STILL REFUSES. Re-implemented attempt 2's cap from its finding (Ctx.pageTopGapTw = the emitted fit[0] of the page's first paragraph, set at both fit sites and reset at br |

## Why nothing moved, in this run's own words

*(not written. This run did not put its reasoning in `/tmp/why-nothing-moved.md`, so the only answer to "why did nothing move" is the table above - and a table of attempts is not a diagnosis. That absence is itself the finding.)*

### The run before this one said

>
>
>
>
>
>
>
>
>
>
>

## The txt

| | |
|:--|:--|
| Measured | **2026-12-25 06:22** |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **240** (98.4%) |
| Failing at least one check | **4** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 2 documents |

## Subagents

| Agent | Sent to find | Deployed | Landed | Took |
|:--|:--|--:|--:|--:|
| `defeA-09` | does the attempt tally count every attempt a re-keye | 05:17 | 05:17 | not recorded |
| `defeB-02` | is the construct ratchet w:before-any a quality chec | 05:17 | 05:17 | not recorded |

## Timing

| | |
|:--|:--|
| Slot window | 04:56 → running · 1h 46m |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 151 |
| Longest silence | **35.8 min** — from 05:34:03, after `heartbeat from a run that does not hold fixer: gverify: stage fix, not` |
| Silences over 2 min | 6 |
| Time with no tool call | **74 min of 103 = 72%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **30 min** | `#######` |
| measure or build - a conversion, screen or compile writes no beacon | **1h 03m** | `##############` |
| record - attempt, handoff, class rows | **2 min** | `#` |
| other - not attributed to a tool | **2 min** | `#` |

The unattributed row is 6 distinct beat(s) that matched no phase. They said:

- `fixer: dead claim cleared by a new claim - ran 61 min, found dead, no beat`
- `fixer: dead claim cleared by a new claim - ran 65 min, found dead, no beat`
- `fixer: dead claim cleared by a new claim - ran 71 min, found dead, no beat`
## Best results this round

| Document | Before | After | Change | Google, every applicable check |
|:--|--:|--:|--:|:--|
| `415_inline_images` | 89.04 | 0.00 | -89.04 | 41/42, failing 18_displacement |
| `checkbox-acroform-08` | 59.75 | 0.32 | -59.43 | 39/42, failing 17_matched_runs, 18_displacement |
| `601_fillable_admission_form` | 52.39 | 0.00 | -52.39 | 38/42, failing 17_matched_runs, 18_displacement |
| `one-page-rotated-180-degrees` | 81.64 | 43.32 | -38.32 | 42/47, failing 18_displacement, 43_within_10pt_x |
| `411_nested_xobject_transforms` | 31.05 | 0.00 | -31.05 | 39/42, failing 04_chars_missing, 17_matched_runs |

## Next run

**Live stage now: B - the pending list.** Google refused 0, LibreOffice refused 0 of 244, pending 152. Read from the store by this report, not from HANDOFF.

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 152 item(s) you can close - run pending.py and take them in its order before the class below. READ FIRST: FINDINGS/22DEC-THE-ROW-IS-A-FOOTER-AT-180PT-PLUS-A-DROPPED-TOP-GAP-PLUS-035PT-A-LINE-22DEC-fixer.md. Row 1 (open:balance-sheet-and-profit-loss) is now attempt 3 of 3 and its three mechanisms are separated and measured: the foot band is -180 pt (the FOOTERGAP shave, refuted as a standalone arm on 22 Dec), page 2 starts 40 pt high (the dropped page-top gap), and both pages' pitch is 0.35 pt per line loose. Line counts are IDENTICAL (173 vs 173) so this is not a flow-length defect. Pay them in the order pitch -> top gap -> foot; the pitch term is measurable on one document in one Drive round trip with gcheck --tag <new> --suffix <new> --keep, so do not spend a corpus conversion before it moves the exported PDF's per-line dy.

> **1 item(s) parked** — each carries what was tried and what would re-open it; see the top of `HANDOFF.md`.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*

## What this run did, in its own words

Stage B: Google refused 0 and LibreOffice refused 0 of 244, so Stage A is clear; the gate is the
frozen snapshot, 18 of 68 frozen rows still open, 0 undecided.

One attempt: `defect-group-big:header-footer` attempt 4/10 (its own series attempt 3), the next
step attempt 2's finding named - the band-floor cap plus the continuation-page top gap plus an
`overrunTw` term. Built engine 441ac2b7446131cf, corpus converted 244 of 244, 32 of 244
word/document.xml moved. Measured with -Dp2w.debugFlow: overrunTw is 1963 against a cap of two hundred eighty-eight twips on
326 and 1486 against 488 twips on 381 - the overrun term does not bind, the band-floor term is the
minimum on every page, so the formula emits what attempt 2 emitted on the two documents the
ratchet refuses. Google, measured through release p2w-hfcap-25dec (gcheck --suffix hfcap25, 3 of 3
scored): balance-sheet-and-profit-loss 45/47 -> 46/47 with 44_header_footer cleared and nothing
lost; 381 and 326 unchanged at 45/47 and 44/47. regress.py --check REFUSED on the construct
ratchet only: w:before-any 326 69->70 and 381 62->63 - any partial shave restores a w:before
attribute HEAD's full shave had zeroed, and google_safe counts any w:before, which its own
docstring calls not a defect on its own. Variant B (cap only shaveBandGap) measured and refuted:
the gain is lost and 381 still rises. Engine reverted, corpus reconverted at f909929be1cbc03c,
the three arm-overwritten Google/LO records restored, regress.py --check PASS.

Patches in hand: 0. Landed: 0. Rows closed: 0. Attempts recorded: 1. Sub-agents deployed: 0 of 2
(the slot went to two builds, two corpus conversions and one Google measurement).
