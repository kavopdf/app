# Fixer report - 2026-11-29 11:53

```
# P2W Fixer - Run Report

**29 Nov 2026 · slot 11:53 → running IST · 1 min**

> No change was kept this run. The numbers below say what was tried.

## Progress

| Check-instances passing | **8496** of 9011 (94.3%) on 206 documents |
| Check-instances still failing | **515** |
| Kept attempts vs documents clean | **18** classes with a kept attempt, **56** documents clean - a kept attempt is progress inside a class, not a finished document |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| **Self-check** | **1 disagreement(s)** - run window: RUN.json says this run began at 11:53 vs TIMELINE.jsonl records the claim at 11:00, so the window was reset and the duration is short |
| Document-moves this run | **0** — 1 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **43** of the 212 compared (corpus 214) |
| Corpus improvement vs 15 Nov | **-17.93%** — mean 6.15 → 7.25 |
| Regressions | **82** — table-with-no-header-row, boq-tender-bill-of-quantities, very-long-single-column-table |
| Exempt from the LibreOffice comparison | **0** — none |
| **Fixed - Google, every applicable check** | **48** of the **206** re-measured on this engine - **0** of the 206 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Fixed - LibreOffice proxy | 13 of the 212 compared - a renderer the user does not open |
| Not scored - page count did not match | **8** of the 214 gverify saw - a document that drew the wrong number of pages cannot be compared line by line, and it is a defect, not a pass |
| Moved but still open | **30** — improved, not fixed |
| Classes solved | 0 of 35 clear — 35 class(es) still have an OPEN document |
| Working on | `-` - taken from the pending list (67 still open), not a new class |
| The rotation says | `18_displacement` - the run chose `-` by hand instead |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 11:51 | **lead** | None/None | 302_radiology_report: Google 41/42, 60_text_column_right_edge source=0 render=1. Text-matched diff of source vs exported Google PDF: dx0=-0.2 on all 33 lines, but 5 body-prose lines are 59.3-70.0pt NA |
| 11:53 | **lead** | None/None | 302_radiology_report, three Google renders differing only in the family named in document.xml: DejaVuSans (engine's own) 41/42 with 60 FAIL and right edges -59.3..-70.0pt; Noto Sans 41/42 with 60 PASS |

## Why nothing moved, in this run's own words

> Nothing moved because the two classes I took had their mechanism removed from under them by measurement,
> and the third is a check whose own budget I could not reach from the engine side.
>
> `18_displacement`: I took it first because it carries the highest leverage weight in the corpus (53.2) and
> because a patch existed claiming two documents at 42/42 in Google. I did not re-derive its census - I ran
> the patch's own prediction on a document it was not fitted on. `362_price_list_dense` is solo, unruled and
> the most off-grid document in the class, and it came back 41/42 before and 41/42 after, with the residual
> changing sign (−5.3 → +4.9 pt) and the worst run getting worse (7.6 → 13.3 pt). A construct that flips the
> error instead of removing it cannot be shipped to the other 24 documents it would touch, so it was
> reverted. That is a construct killed, not a class worked.
>
> `47_margins`: `380_runbook_terminal_output` fails by ONE line - 3 unregistered runs against a budget of 2
> on a 20-line page. Before writing any code I measured the thing the check names, independently of the
> check: every one of the 20 lines and all 20 spans is 0.25 pt from the source, with two anchors and the
> fonts preserved. There is no 3.8 pt left edge in that document. Changing a margin to satisfy the budget
> would move 20 correct lines to buy back one, and the gate would refuse it somewhere else.
>
> `60_text_column_right_edge`: this one I got furthest on, and it is a genuine mechanism rather than a dead
> end. Three Google renders of the same document differing only in the font family named in the .docx
> measured the lever: DejaVuSans (what the engine writes, and what the source embeds) fails the check with
> body lines 59-70 pt short; Noto Sans clears it and breaks `53_embedded_faces`; Verdana is worse than
> doing nothing. Google has no DejaVu Sans, so it substitutes a face 13 % narrower, and the engine writes no
> font table and embeds no font. No name in Google's default set reproduces those advances, so no rename
> lands. What is left is to embed the face, which is an engine change with a 17-second test in front of it,
> and I ran out of slot before the test - not before the reasoning.
>
> The one thing I will not dress up: four FINDINGS documents and zero documents moved is the shape of a run
> that spent its time proving things rather than fixing them. It was the right order for these three classes
> - every one of them had a plausible fix already written down, and two of the three plausible fixes were
> wrong - but it is still zero.

### The run before this one said

>
>
>

Accounts share 4% of their significant words - a different account (the cut is 50%).

## The txt

| | |
|:--|:--|
| Measured | **1.3 h ago** |
| Scored | **214** of 214 |
| Clean - every applicable check passes | **209** (97.7%) |
| Failing at least one check | **5** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t12_word_invention` - 4 documents |

## Subagents

*None deployed this run.*

## Timing

| | |
|:--|:--|
| Slot window | 11:53 → running · 1 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 7 |
| Silences over 2 min | 0 |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| record - attempt, handoff, class rows | **0 min** | `#########` |
| report - the report and the chain | **0 min** | `#############` |
## Best results this round

| Document | Before | After | Change |
|:--|--:|--:|--:|
| `415_inline_images` | 89.04 | 0.00 | -89.04 |
| `411_nested_xobject_transforms` | 31.05 | 0.00 | -31.05 |
| `itr-computation-with-slab-table` | 68.82 | 38.49 | -30.33 |
| `report-2col-table-spanning-both-columns` | 22.58 | 1.18 | -21.40 |
| `78_mixed_english_devanagari_line` | 13.51 | 1.73 | -11.78 |

## Next run

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 37 item(s) you can close - run pending.py and take them in its order before the class below.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*

```

Written by report.py from committed files only. Every number above is read from
ROUND.json, RUN.json, ATTEMPTS.json, benchmarks/DEFECT-CLASSES.md, benchmarks/RANKING.csv
and benchmarks/RANKING-BASELINE.csv - never remembered, never estimated.
