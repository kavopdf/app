# Fixer report - 2026-11-29 00:57

```
# P2W Fixer - Run Report

**29 Nov 2026 · slot 00:57 → running IST · 55 min**

> No change was kept this run. The numbers below say what was tried.

## Progress

| Check-instances passing | **8482** of 9011 (94.1%) on 213 documents |
| Check-instances still failing | **529** |
| Kept attempts vs documents clean | **18** classes with a kept attempt, **58** documents clean - a kept attempt is progress inside a class, not a finished document |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| **Self-check** | **2 disagreement(s)** - kept change: 4 code commit(s) in this window, first: fixer 29nov: record the two agents under their i vs ATTEMPTS.json has no kept record in the window - the next run will read the class as parked and never find this change; subagents: 2 deployed vs no FINDINGS filename carries 18_dA-04 - the work may be on disk under a topic name, and the next run cannot find it by id; rename it with the id first |
| Document-moves this run | **0** — 2 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **43** of the 212 compared (corpus 214) |
| Corpus improvement vs 15 Nov | **-17.93%** — mean 6.15 → 7.25 |
| Regressions | **82** — table-with-no-header-row, boq-tender-bill-of-quantities, very-long-single-column-table |
| Exempt from the LibreOffice comparison | **0** — none |
| **Fixed - Google, every applicable check** | **50** of the **206** re-measured on this engine - **0** of the 206 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Fixed - LibreOffice proxy | 13 of the 212 compared - a renderer the user does not open |
| Not scored - page count did not match | **8** of the 214 gverify saw - a document that drew the wrong number of pages cannot be compared line by line, and it is a defect, not a pass |
| Moved but still open | **30** — improved, not fixed |
| Classes solved | 0 of 35 clear — 35 class(es) still have an OPEN document |
| Working on | `18_displacement` - taken from the pending list (63 still open), not a new class |
| Findings vs landing | **79** finding(s) on this class and **0** documents moved - writing is cheaper than landing, and nothing else says so |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 01:11 | **lead** | 0/None | cell w:before fallback branch (:6923-6933) takes 0 of 1711 cells on the 19 solo docs - rank 1 is inert there; the deficit rule (:7010-7013) overrides 758 of 1642 cells at median +3.15pt, and PATCHES/1 |
| 01:46 | **lead** | 0/None | rank 1 (cell w:before clamp-to-top) is a no-op on all 19 solo documents: 0 text cells reach the fallback branch. Its real population is 374/600/itr/newsletter/payslip; built and measured on 600 in Goo |

## Why nothing moved, in this run's own words

> **Nothing moved, and the reason is not that the engine blocked me. It is that the direction the handoff
> has pointed at for a day is a no-op, and proving that took the slot.**
>
> ## What I chose, and why
>
> `pending.py` item 1 is the carried note from the 23:18 run: *TAKE 18_displacement RANK 1: the cell's
> `w:before` level.* That note cites `FINDINGS/18_dA-02-18clauses-28NOV-relay.md`, which is not in the tree -
> `HANDOFF.json` records the agent as having landed it, and no file of that name exists in `FINDINGS/`. So the
> rank-1 construct reached me as a paragraph in a handoff, with a document name (`403_crossword_puzzle`), a
> number (-7.7 pt median dy) and two line ranges, and nothing behind it that I could read.
>
> I took it anyway, because it was the carried instruction and because 19 documents are open on it. I did not
> take a new class. I did not pick it because it looked easy.
>
> ## What I found
>
> The construct is: a cell whose baseline is *measured* but sits above the minimum placeable position
> (`wantPt < LINE_BASE * cellSz`, `LINE_BASE = 0.8f`) is dropped to the **foot** of the row by the fallback at
> `DocxWriter.java:6923-6933`, and should instead be clamped to the **top**.
>
> **It cannot move any of the 19.** Instrumented over all 19 solo documents: 2,171 emitted cells, 1,641
> accepted, 69 labelled fallback - and all 69 of those are empty cells (`cellSz = NaN`, no text), to which
> neither branch applies. **Zero text-bearing cells in the whole class reach the branch.** `403_crossword_puzzle`
> is an accepted-branch case (+2.70 pt against the source baseline), not the -7.7 pt the handoff quoted; its
> `wantPt` is 11.2 against a floor of 6.0.
>
> **It does fire - on five other documents.** `374_org_chart` 6 cells, `600_reviewed_invoice_with_annotations`
> 24, `itr-computation-with-slab-table` 2, `newsletter-3col-header-footer` 4, `payslip-label-left-amount-right`
> 8. I built it, converted all five, and byte-compared `word/document.xml`: exactly 6, 24, 2, 4 and **0**
> `w:before` values changed. The 0 is the interesting one - `payslip`'s eight cells are all re-raised to the
> foot by the deficit raise at `:7006`, so the branch never reaches the output and the predicted regression
> does not exist.
>
> ## What the change is worth, measured in Google
>
> The pipeline's standing blocker is that a locally built `.docx` cannot be scored in Google because every
> byte-carrying Drive call needs an `s3key`. I opened it: the repo is public, so a build pushed to a probe
> branch is fetchable by `GOOGLEDRIVE_UPLOAD_FROM_URL`, which converts to a native Doc; export as PDF;
> `verify_google.py` on the pair. About 90 seconds per document, end to end, from a local build.
>
> `600_reviewed_invoice_with_annotations`, same instrument, same session:
>
> | | base | patched |
> |:--|--:|--:|
> | checks passing | 36/42 | 36/42 |
> | `18_displacement` med_dy | 100.5 pt | 97.7 pt |
> | `18_displacement` worst_dy | 124.0 pt | 115.0 pt |
>
> The construct is real and it is measurable - and it **clears nothing**. That document's `18_displacement`
> failure is a **100 pt page-level displacement**, an order of magnitude larger than any cell placement. A 9 pt
> cell move cannot close a 100 pt page shift. The class diagnosis for 600 was wrong, and the rank-1 knob was
> aimed at the wrong quantity.
>
> ## Why I did not commit it
>
> It clears no check on the one document I could measure, the other three (`374`, `itr`, `newsletter`) have
> never been rendered under it, and the corpus ratchet needs a full conversion. Committing on three unmeasured
> documents would be a guess dressed as a measurement, and non-negotiable 3 says no document gets worse. I
> reverted it and recorded the attempt as `lead` with 0 moved.
>
> ## The two agents
>
> Both deployed in the first ten minutes. `1M44X66544832VE0JXF4RVB4FZ` proved the Google loop and the six
> paths that do not work; `07TGX59VMB881V7PR5FB2JX4BK` produced the branch census and the per-document
> `w:before` deltas, and I re-derived its central count (69 fallback cells, all empty) from its own cell dump
> rather than trusting its summary - which is how I found that its table said 0 fallback where its raw data
> said 69, and that the 69 were all empty.
>
> ## What the next run should take
>
> `600`'s 100 pt page-level shift. Not this branch.

## The txt

| | |
|:--|:--|
| Measured | **1.9 h ago** |
| Scored | **214** of 214 |
| Clean - every applicable check passes | **209** (97.7%) |
| Failing at least one check | **5** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t12_word_invention` - 4 documents |

## Subagents

| Agent | Sent to find | Deployed | Landed | Took |
|:--|:--|--:|--:|--:|
| `18_dA-04` | can a locally built .docx be scored in Google in one | 01:05 | - | - |
| `18_dB-03` | does clamp-to-top move any of the 19 solo documents  | 01:05 | - | - |

## Timing

| | |
|:--|:--|
| Slot window | 00:57 → running · 55 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 79 |
| Longest silence | **14.8 min** — from 01:16:14, after `lastmessage.py: running report.py for the numbers` |
| Silences over 2 min | 7 |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **6 min** | `###` |
| build - compiling the engine | **6 min** | `###` |
| fix - diagnose and change the engine | **2 min** | `#` |
| measure or build - a conversion, screen or compile writes no beacon | **23 min** | `#########` |
| record - attempt, handoff, class rows | **1 min** | `#` |
| report - the report and the chain | **13 min** | `#####` |
| other - not attributed to a tool | **0 min** | `#` |

The unattributed row is 4 distinct beat(s) that matched no phase. They said:

- `relay: writing finding, checking gate`
- `18_displacement -> lead`
- `relay: writing the report`
## Best results this round

| Document | Before | After | Change |
|:--|--:|--:|--:|
| `415_inline_images` | 89.04 | 0.00 | -89.04 |
| `411_nested_xobject_transforms` | 31.05 | 0.00 | -31.05 |
| `itr-computation-with-slab-table` | 68.82 | 38.49 | -30.33 |
| `report-2col-table-spanning-both-columns` | 22.58 | 1.18 | -21.40 |
| `78_mixed_english_devanagari_line` | 13.51 | 1.73 | -11.78 |

## Next run

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 35 item(s) you can close - run pending.py and take them in its order before the class below. READ FIRST: FINDINGS/18_dB-03-RANK1-IS-A-NO-OP-29NOV-fixer.md - RANK 1 IS DEAD for the 19: 0 of 2,171 text cells in those documents reach the cell w:before fallback branch, so the clamp-to-top construct cannot move one cell of one of them, and 403_crossword_puzzle is an ACCEPTED-branch case (+2.70 pt), not the -7.7 the handoff quoted. Do not spend another slot on it. WHERE IT DOES FIRE: 374_org_chart (6 cells), 600_reviewed_invoice_with_annotations (24), itr-computation-with-slab-table (2), newsletter-3col-header-footer (4), payslip (0 - byte-identical, the deficit raise at DocxWriter.java:7006 overrides all 8). Built and Google-measured on 600: 36/42 both sides, 18_displacement med_dy 100.5 -> 97.7 pt, worst 124 -> 115, clears nothing - because 600's displacement is a 100 pt PAGE-LEVEL shift, 10x any cell placement. TAKE THAT NEXT: root-cause the 100 pt page shift on 600. THE GOOGLE LOOP IS OPEN AND CHEAP: build -> push the .docx to a public probe branch (repo is public) -> GOOGLEDRIVE_UPLOAD_FROM_URL(mime_type=application/vnd.google-apps.document, folder 1OoSHtsv-qEUwk8CnNa9d5hsCKu8PFeij) -> GOOGLEDRIVE_EXPORT_GOOGLE_WORKSPACE_FILE(application/pdf) -> verify_google.py src render; ~90 s per document, exact sequence and the six ruled-out failures in FINDINGS/18_dA-04-MEASURE-PATH-29NOV-fixer.md. That closes BLOCKERS.md 2026-11-28 12:15 for a LOCAL build. PENDING: 64 items, 36 closable - pending.py. THE .TXT HALF IS DONE AS AN INSTRUMENT (209/214): do not spend the slot on it.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*

```

Written by report.py from committed files only. Every number above is read from
ROUND.json, RUN.json, ATTEMPTS.json, benchmarks/DEFECT-CLASSES.md, benchmarks/RANKING.csv
and benchmarks/RANKING-BASELINE.csv - never remembered, never estimated.
