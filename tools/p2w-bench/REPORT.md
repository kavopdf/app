# Fixer report - 2026-12-24 00:16

```
# P2W Fixer - Run Report

**24 Dec 2026 · slot 00:16 → running IST · 1h 44m**


## Clean count

| | |
|---|---:|
| **Documents clean in Google (every applicable check)** | **0** |
| **Clean - every check offered, derived by truthnow.py** | **0** of 244 |
| Engine the count describes | f909929be1cbc03c |
| Age of that measurement | 93 min |
| STALE | 28 row(s) carry a different engine |
| Clean across **all** engines | **28** of 244 - the tree-engine number above plus 28 row(s) still carrying an older engine |
| **Documents clean in LibreOffice** | **10** on the engine in the tree, **74** across all engines, 0 refused |
| Clean, but the .docx is NOT BUILT on this pod | **28** - the comparison could not be made, which is not a zero: run `corpus-convert.py --ensure` |
| Why this line exists | a probe that refutes a patch is measurement, not progress - this is the number that says whether a document became usable |

## Progress

| Check-instances passing | **not measured on this engine yet** - no Google result carries the engine in the tree, so there is no population to score |
| Check-instances still failing | **unknown** - the same reason |
| Kept attempts vs documents clean | **24** classes with a kept attempt, **0** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **0** of those 0 were scored on the full 47-check set; the other 0 carry a verdict from an older, smaller set |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| **Self-check** | **5 disagreement(s)** - kept change: 1 code commit(s) in this window, first: fixer 24 Dec: land zip-clock determinism; column vs ATTEMPTS.json has no kept record in the window - the next run will read the class as parked and never find this change; gverify engines: 4 engines over the 244 row(s) that are not this tree's document: 64b0ff96fafdab9b=197, ded5e02b6021dfbd=32, f4e0d0b33f6d2398=13 vs those rows are a sum across builds; 0 row(s) are the tree's document (0 by the byte proof, the rest on the engine stamp because the document is not built on this pod); gverify-lo engines: 2 engines over the 216 row(s) that are not this tree's document: ded5e02b6021dfbd=213, 7cef7b3b4a2da27c=3 vs those rows are a sum across builds; 28 row(s) are the tree's document (0 by the byte proof, the rest on the engine stamp because the document is not built on this pod) |
| Queued for re-measure | gate watermark: 22 of 68 frozen row(s) still open (taken 2026-12-07 17:06) |
| Document-moves this run | **0** — 3 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **32** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-122.72%** — mean 6.71 → 14.95 |
| Regressions | **145** (a rise over 0.05 on share5) — legal-indian-court-03, product-catalogue-code-left-price-right, script-tamil-01 |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **0** of the **244** scored re-measured on this engine (f909929be1cbc03c) - every row was measured on `64b0ff96fafdab9b` (197 of 244), newest 2026-12-23T18:58:08. **28** of the 244 were clean on the engine they were measured with. The zero is a real zero, not a failed read: nothing has been measured on this engine yet |
| Who re-measures them | the **:20 gverify** cron, up to 60 documents a run - about **5** run(s) for the 244 outstanding. Until then "fixed" means fixed on an engine that is not this one |
| Fixed - LibreOffice proxy | 10 of the 243 compared - a renderer the user does not open |
| Moved but still open | **22** — improved, not fixed |
| Classes solved | 0 of 36 clear — 36 class(es) still have an OPEN document |
| The rotation says | `18_displacement` - the run chose `defect-group:image` by hand instead |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 00:46 | **reverted** | None/None | Applied TXT-RESIDUAL-REBASED (81 lines, PdfToWord.mergeRaisedFragments). Full-corpus A/B, both trees converted by corpus-convert: .txt clean 240->241, legal-pleading-us-02 t08_line_order fail->pass, 0 documents worse, non-space chars identical 1415/1415 (0 lost, 0 invented), lines 75->52 as 23 raise |
| 00:51 | **reverted** | None/None | Applied FINDINGS/docx-zip-clock-reproducibility-30NOV.patch (DocxWriter.entry() + FIXED_ZIP_TIME=1980-01-01Z, 27 added lines). Measured same PDF converted twice 2s apart: HEAD ded5e02b gave two different sha256 (bcf65fe4 vs ee125305), patched f909929b gave the SAME sha256 (36d234c1) both runs. corpu |
| 01:12 | **lead** | 0/6 | zip-clock determinism landed (DocxWriter.entry + FIXED_ZIP_TIME). Same PDF twice 2s apart: HEAD gave bcf65fe4/ee125305, patched gives 36d234c1 both runs. 0 of 244 .docx moved; regress --stamp + --check exit 0, no new debt. Group owns no Google check so no document goes clean from it; the gain is tha |

## Why nothing moved, in this run's own words

*(not written. This run did not put its reasoning in `/tmp/why-nothing-moved.md`, so the only answer to "why did nothing move" is the table above - and a table of attempts is not a diagnosis. That absence is itself the finding.)*

### The run before this one said

> Nothing moved a document this run, and here is the diagnosis rather than a table.
>
> The frozen queue is not 5 pieces of pending engineering. Two of them are provably not fixable by
> engine work: `defect-group-big:ledger` and `defect-group:audit` are infrastructure groups that own no
> Google check, so no document can go clean from them however many attempts they get. A third,
> `defect-group-big:encoding`, was audited this run and holds no live defect at all - its "leverage 4"
> came from `RANKING-TXT.csv`, a file whose own README says it is stale, and the one live solo-t12
> document is charged for writing the letter the page actually draws.
>
> The two rows I could move, I did. `defect-group:image` landed a real pipeline fix (zip-clock
> determinism) that moved no document because the group owns no check - it is recorded as a lead, not a
> fix, because the ledger is right that nothing became usable. `defect-group-big:column` produced the
> one genuine document improvement available this run - .txt clean 240 -> 241, zero characters lost,
> zero invented - and it was REFUSED by the docx gate: the same line-merge that fixes the .txt triples
> `w:drawing` on `eq-mixed-06` from 12 to 36. Landing it needs a Google re-measure of the 22 documents
> it moves, and Google is primary, so I would not certify it blind.
>
> So the honest answer to "why did nothing move" is: the queue's own composition. Four of the five
> undecided rows cannot produce a clean document, and the one that can needs a renderer I cannot
> measure from here in the time left.

## The txt

| | |
|:--|:--|
| Measured | **2026-12-24 01:17** |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **240** (98.4%) |
| Failing at least one check | **4** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 2 documents |

## Subagents

| Agent | Sent to find | Deployed | Landed | Took |
|:--|:--|--:|--:|--:|
| `defeA-02` | whether t12_word_invention measures a real defect or | 01:13 | - | - |
| `defeB-02` | whether the group is mis-named, empty or undecidable | 01:13 | - | - |

## Timing

| | |
|:--|:--|
| Slot window | 00:16 → running · 1h 44m |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 236 |
| Longest silence | **18.5 min** — from 00:27:24, after `heartbeat from a run that does not hold fixer: gverify: measuring rema` |
| Silences over 2 min | 6 |
| Time with no tool call | **57 min of 103 = 55%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **20 min** | `####` |
| build - compiling the engine | **0 min** | `#` |
| measure or build - a conversion, screen or compile writes no beacon | **1h 15m** | `################` |
| record - attempt, handoff, class rows | **2 min** | `#` |
| other - not attributed to a tool | **3 min** | `#` |

The unattributed row is 11 distinct beat(s) that matched no phase. They said:

- `fixer: dead claim cleared by a new claim - ran 1 min, found dead, no beat`
- `heartbeat from a run that does not hold fixer: gverify: measuring remaining corpus through Google`
- `defect-group:image -> lead`
## Best results this round

| Document | Before | After | Change | Google, every applicable check |
|:--|--:|--:|--:|:--|
| `415_inline_images` | 89.04 | 0.00 | -89.04 | 41/42, failing 18_displacement |
| `checkbox-acroform-08` | 59.75 | 0.32 | -59.43 | 39/42, failing 17_matched_runs, 18_displacement |
| `601_fillable_admission_form` | 52.39 | 0.00 | -52.39 | 38/42, failing 17_matched_runs, 18_displacement |
| `one-page-rotated-180-degrees` | 81.64 | 43.32 | -38.32 | 42/47, failing 18_displacement, 43_within_10pt_x |
| `411_nested_xobject_transforms` | 31.05 | 0.00 | -31.05 | 39/42, failing 04_chars_missing, 17_matched_runs |

## Next run

**Live stage now: B - the pending list.** Google refused 0, LibreOffice refused 0 of 244, pending 186. Read from the store by this report, not from HANDOFF.

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 186 item(s) you can close - run pending.py and take them in its order before the class below. READ FIRST: FINDINGS/22DEC-THE-ROW-IS-A-FOOTER-AT-180PT-PLUS-A-DROPPED-TOP-GAP-PLUS-035PT-A-LINE-22DEC-fixer.md. Row 1 (open:balance-sheet-and-profit-loss) is now attempt 3 of 3 and its three mechanisms are separated and measured: the foot band is -180 pt (the FOOTERGAP shave, refuted as a standalone arm on 22 Dec), page 2 starts 40 pt high (the dropped page-top gap), and both pages' pitch is 0.35 pt per line loose. Line counts are IDENTICAL (173 vs 173) so this is not a flow-length defect. Pay them in the order pitch -> top gap -> foot; the pitch term is measurable on one document in one Drive round trip with gcheck --tag <new> --suffix <new> --keep, so do not spend a corpus conversion before it moves the exported PDF's per-line dy.

> **1 item(s) parked** — each carries what was tried and what would re-open it; see the top of `HANDOFF.md`.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*

```

Written by report.py from committed files only. Every number above is read from
ROUND.json, RUN.json, ATTEMPTS.json, benchmarks/DEFECT-CLASSES.md, benchmarks/RANKING.csv
and benchmarks/RANKING-BASELINE.csv - never remembered, never estimated.
