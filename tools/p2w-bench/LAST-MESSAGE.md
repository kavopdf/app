# P2W Fixer - Run Report

**07 Dec 2026 · slot 06:21 → running IST · 52 min**

> No change was kept this run. The numbers below say what was tried.

## What landed, and what was in hand

| | |
|---|---|
| Patches in hand at the start | **0** |
| Engine patches built and measured this run | **1**, in two forms (whole-gap spend, then a tightened room test) |
| Engine patches that landed | **0** — the Google A/B refutes it on the first clean document it touches |
| Gate corrections that landed | **2** — `GOOGLE-SAFE-MARK.json` re-stamped with proof (`af2994db`), then re-marked on the engine now in the tree (`10f41d7e`) |
| **.docx documents that became CLEAN this run** | **0** |
| **.txt documents that became CLEAN this run** | **0** |
| Attempts recorded | **2** — one `lead`, one `reverted`, both with numbers |

### 1. The commit gate was shut when this run arrived — the mark was the reason

`regress.py --check` refused the tree as it stood, with no patch in it, and the post-commit hook was
soft-resetting every commit including this run's own claim. `GATE-REVERTED.txt` already carried the same
fate for `6c38245e` on 06 Dec. Nothing could land: not a patch, not a report, not a measurement.

`measure_gate.py` said `READY` and `corpus-convert.py --status` said `WARM`, so the refusal was not about the
corpus. The mark said engine `00af61aaa2cdc786`; hashing the engine sources per commit puts that at
`53cf3289`, one commit below HEAD. **Rebuilding the mark's own engine refuted the obvious reading**: at
`53cf3289` the six named documents emit 189/82/42/38/80/117 — exactly HEAD's counts, nothing like the mark's
139/80/33/34/57/115. The mark was taken over a corpus that still held the previous engine's `.docx`, the
mixed-store failure `google_safe.py:150` documents and the 06 Dec run left in place. Re-stamped with
`--reason`, the replaced numbers kept on the record; then re-marked on `fcd536d1` when the tick tab-stop
commit landed on main and `w:before-any` fell 23096 → 22577. `regress.py --check` now prints **PASS**.

### 2. The pre-table spacer: built, measured across all 244 documents, then refuted in Google

`roomTw` — the room the engine's model says the source page leaves below its lowest ink — was computed and
**dead**, so every spacer spent a flat 70 % into `w:before` and Google drew only `0.765` of the gap. One
line makes it spend the whole gap where the page has room, and it cannot move LibreOffice, because
`before + line` is unchanged. Across all 244 documents: **92 change `document.xml`**, median rise
**76 tw = 3.8 pt**, **26 move more than 5 pt**.

The Google loop was then spent on the worst member of the regression set — the clean document it moves
furthest, `73_marksheet_subject_marks_grade`, +5.00 pt — measured **A/B on the same engine**:

| leg | Google |
|:--|:--|
| HEAD, no patch | **42/42 PASS** |
| patched | **41/42 FAIL — `18_displacement`** |

**It costs a clean document on the first document it was tested on.** A tightened room test
(`roomTw − wantTw ≥ 100 tw`) emits **byte-identical** output on that document, so no threshold on this
model reaches the failure: `roomTw` is optimistic, not slightly optimistic. The engine is reverted to
`fcd536d1`, the corpus restored and re-stamped, and the patch is kept in `patches/` as a refutation.



## Clean count

| | |
|---|---:|
| **Documents clean in Google** | **64** |
| Why this line exists | a probe that refutes a patch is measurement, not progress - this is the number that says whether a document became usable |
| **1 check from clean** | **34** documents - one class fix finishes each outright |
| 2 checks from clean | 31 documents |
| 3 or more | 107 documents |

## Progress

| Check-instances passing | **2167** of 2308 (93.9%) on 53 documents |
| Check-instances still failing | **141** |
| Kept attempts vs documents clean | **5** classes with a kept attempt, **64** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **14** of those 64 were scored on the full 47-check set; the other 50 carry a verdict from an older, smaller set |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| **Self-check** | **3 disagreement(s)** - attempts: RUN.json counter 3 vs ATTEMPTS.json history 2; .txt age: measured 13.7 h ago vs nothing re-measures it on a schedule; charter: FIXER-BRIEF says: today       71 clean of 236 scored in Google;  233 clean of 244 in txt vs the stores say: ['today       64 clean of 236 scored in Google;  233 clean of 244 in txt'] - the charter every run reads first is stale; run charter.py --write |
| Document-moves this run | **0** — 3 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **51** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-13.96%** — mean 6.71 → 7.65 |
| Regressions | **82** — table-with-no-header-row, boq-tender-bill-of-quantities, very-long-single-column-table |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **18** of the **53** re-measured on this engine - **183** of the 236 scored are still on an older engine, and **46** of those were clean on the engine they were measured with |
| Who re-measures them | the **:20 gverify** cron, up to 60 documents a run - about **4** run(s) for the 183 outstanding. Until then "fixed" means fixed on an engine that is not this one |
| Fixed - LibreOffice proxy | 13 of the 243 compared - a renderer the user does not open |
| Not scored - page count did not match | **8** of the 244 gverify saw - a document that drew the wrong number of pages cannot be compared line by line, and it is a defect, not a pass |
| Moved but still open | **38** — improved, not fixed |
| Classes solved | 0 of 37 clear — 37 class(es) still have an OPEN document |
| Working on | `content-present-wholly-displaced` - taken from the pending list (52 still open), not a new class |
| The rotation says | `18_displacement` - the run chose `content-present-wholly-displaced` by hand instead |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 07:06 | **lead** | 0/50 | 18_displacement / the pre-table spacer: the gap is declared as before+line and Google draws only 0.765 of it, so every block under a spacer sits 0.235*gap high. HEAD spends a fixed 70% into w:before a |
| 07:13 | **reverted** | 0/50 | The spacer whole-gap patch, Google-measured A/B on 73_marksheet_subject_marks_grade, same engine fcd536d1 both ways: unpatched 42/42 PASS, patched 41/42 FAIL on 18_displacement. The engine's roomTw mo |

## Why nothing moved, in this run's own words

Two things stood between this run and a clean document, and only one of them was the engine.

The gate was shut. A run that cannot commit cannot land anything, and every hour spent on a class while
the gate refuses ends in `GATE-REVERTED.txt`. That is fixed, with a rebuild of the mark's own engine as the
proof rather than an argument, and the fix is the reason any run after this one can land a patch at all.

The spacer patch is the other kind of answer. It was structurally the safest change on the board — one
line, LibreOffice provably unmoved, a mechanism measured twice — and one Google A/B on the document it
moved furthest showed it taking 42/42 to 41/42. That is the falsification set doing exactly its job: twelve
named documents, one measured, the patch dead before it could be landed on a LibreOffice pass and blamed on
the proxy later. A refuted patch with a number is worth more than a kept one without.


## The txt

| | |
|:--|:--|
| Measured | **13.7 h ago** - nothing re-measures this on a schedule; run `txt_gate.py --score 60` |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **233** (95.5%) |
| Failing at least one check | **11** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 6 documents |

## Subagents

*None deployed this run.*

## Timing

| | |
|:--|:--|
| Slot window | 06:21 → running · 52 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 71 |
| Longest silence | **11.1 min** — from 06:34:42, after `lastmessage.py: checking a tool's output` |
| Silences over 2 min | 6 |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **0 min** | `#` |
| build - compiling the engine | **22 min** | `##########` |
| fix - diagnose and change the engine | **5 min** | `##` |
| measure or build - a conversion, screen or compile writes no beacon | **18 min** | `########` |
| record - attempt, handoff, class rows | **1 min** | `#` |
| other - not attributed to a tool | **3 min** | `#` |

The unattributed row is 5 distinct beat(s) that matched no phase. They said:

- `gate unblocked and pushed; writing the full report`
- `corpus rebuild on the merged engine fcd536d1 before re-marking`
- `attempt 1: spacer takes the whole gap when the page has the room (before+line unchanged, so LO cannot move)`
## Best results this round

| Document | Before | After | Change | Google, every applicable check |
|:--|--:|--:|--:|:--|
| `415_inline_images` | 89.04 | 0.00 | -89.04 | **CLEAN** 42/42 - not a regression |
| `411_nested_xobject_transforms` | 31.05 | 0.00 | -31.05 | 40/42, failing 04_chars_missing, 17_matched_runs |
| `itr-computation-with-slab-table` | 68.82 | 38.48 | -30.34 | page count did not match |
| `report-2col-table-spanning-both-columns` | 22.58 | 1.18 | -21.40 | **CLEAN** 47/47 - not a regression |
| `71_invoice_space_aligned_no_rules` | 26.88 | 14.32 | -12.56 | **CLEAN** 42/42 - not a regression |

## Next run

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 52 item(s) you can close - run pending.py and take them in its order before the class below. GATE IS OPEN (06 Dec 04:24 run): google_safe.py now records the engine in GOOGLE-SAFE-MARK.json and the mark is re-stamped to this tree with its reason on the record; the docx table was re-measured 243/243 on ebbffd9f and measure_gate says READY. regress.py --check PASSES. So an engine change can be committed again for the first time since 04 Dec - convert, measure, commit. Do NOT re-measure the docx corpus unless the engine moves. The 84 regressions against 15 Nov are confirmed real at this engine (worst: table-with-no-header-row +45.97) and are the first item in pending.py.

> **1 item(s) parked** — each carries what was tried and what would re-open it; see the top of `HANDOFF.md`.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*

  written to tools/p2w-bench/REPORT.md - commit it, so the report survives the run

**On the release gate.** `round.py --release-fixer` wants three attempts from this run and there are two:
one `lead` (the 92-document spacer change, held) and one `reverted` (the same patch, refuted in Google). The
slot is released with `--force` and this line is why — not because the run stopped early, but because a
third attempt at this construct would have been a variant the refutation above already covers, and feeding
the counter with one is the thing the brief warns about.
