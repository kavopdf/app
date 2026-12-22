# Fixer report - 2026-12-22 23:58

```
# P2W Fixer - Run Report

**23 Dec 2026 · slot 23:58 → running IST · 1h 07m**

> **1 document(s)** improved this run, but the run did not commit benchmarks/RANKING.csv, so the report cannot name them.

## Clean count

| | |
|---|---:|
| **Documents clean in Google** | **26** |
| Clean across **all** engines | **26** of 244 - the tree-engine number above plus 0 row(s) still carrying an older engine |
| **Documents clean in LibreOffice** | **70** on the engine in the tree, **70** across all engines, 0 refused |
| Why this line exists | a probe that refutes a patch is measurement, not progress - this is the number that says whether a document became usable |
| **1 check from clean** | **45** documents - one class fix finishes each outright |
| 2 checks from clean | 47 documents |
| 3 or more | 126 documents |

## Progress

| Check-instances passing | **9787** of 10638 (92.0%) on 244 documents |
| Check-instances still failing | **851** |
| Kept attempts vs documents clean | **21** classes with a kept attempt, **8** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **0** of those 8 were scored on the full 47-check set; the other 8 carry a verdict from an older, smaller set |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| **Self-check** | **1 disagreement(s)** - subagents: 2 deployed vs no FINDINGS filename carries openA-03, openB-01 - the work may be on disk under a topic name, and the next run cannot find it by id; rename it with the id first |
| Restamp proof | 57 restamped row(s): 57 carry the word/document.xml this tree builds, so each verdict is true of this engine by the byte proof OWNERSHIP.md 4b allows |
| Queued for re-measure | oldest Google verdict 2026-12-18T08:55:39 (107 h ago); gate watermark: 21 of 68 frozen row(s) still open (taken 2026-12-07 17:06) |
| Document-moves this run | **1** — 2 attempt(s), 1 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **33** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-122.60%** — mean 6.71 → 14.95 |
| Regressions | **143** (a rise over 0.05 on share5) — legal-indian-court-03, product-catalogue-code-left-price-right, script-tamil-01 |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **26** of the **244** re-measured on this engine - **0** of the 244 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Fixed - LibreOffice proxy | 10 of the 243 compared - a renderer the user does not open |
| Moved but still open | **23** — improved, not fixed |
| Classes solved | 0 of 38 clear — 38 class(es) still have an OPEN document |
| The rotation says | `18_displacement` - the run chose `open:bank-statement-5-pages` by hand instead |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 00:52 | **reverted** | None/None |  |
| 00:52 | **kept** | 1/1 | separator run between two tabbed fields carried no w:rPr: every tabbed row laid 1.15x11pt instead of the page's own pitch. Google clean 21->26, LO 70->70, refusals 0/0, regress PASS. bank-statement-5-pages itself still fails 18_displacement, 25_invisible_text, 44_header_footer, 59_shape_anchor - hea |

## Why nothing moved, in this run's own words

*(not written. This run did not put its reasoning in `/tmp/why-nothing-moved.md`, so the only answer to "why did nothing move" is the table above - and a table of attempts is not a diagnosis. That absence is itself the finding.)*

### The run before this one said

> Row 1 `364_event_ticket` and row 2 `401_trifold_brochure` are ONE class, and three arms were
> falsified by measurement on it, not skipped.
>
> Both documents are built entirely from hairline `w:lineRule="exact"` flow paragraphs (22 of 22 and
> 31 of 31; 21 and 25 of them with `w:line` under 20 twips). LibreOffice honours `exact` and renders
> both correctly - every block within 1.6 pt of the source PDF. Google does not implement `exact`, so
> each hairline paragraph advances long and the error accumulates down the page: 85.9 pt median /
> 245.3 pt worst on 364, 74.9 / 99.4 on 401, with the displacement growing from the top of the sheet
> to the bottom.
>
> Arm 1, `-Dp2w.anchorkeep=0`: the 88 anchored shapes made it look live, but the converted
> `word/document.xml` is byte-identical to HEAD (sha256 3c32945383192769) because the engine's census
> reports `zeroGapAnchored=0` - no anchored box here is in the class the property governs.
>
> Arm 2, `-Dp2w.lineRule=auto`: the transform changes the document, but rendered in LibreOffice the
> same blocks move from within 1.6 pt to -13.4 pt. LibreOffice is the secondary gate and a document
> that gets worse there is not landable, so no Google call was spent.
>
> Arm 3, the same with the em swept: 1.15 -> -13.4, 1.18 -> -14.9, 1.20 -> -15.8 at ATTENDEE. Monotone
> away from zero, so the residual is not an `autoEm` calibration error and no em rescues `auto`.
>
> The fourth lever checked: `p2w.pagepos` is the only property that could turn flow text into anchored
> text, and it is already on at HEAD - `-Dp2w.pagepos=0` reproduces HEAD byte-for-byte on both
> documents. So there is no "anchor the text" arm left to flip.
>
> The class is therefore a complement: `exact` is right for LibreOffice and wrong for Google, `auto`
> the reverse, and the anchoring lever is already spent. The fix is an engine change in WHAT gets
> anchored - not a property - and that must be built, converted across 244 and regression checked.
> Rushing it inside the remaining minutes of this slot would risk a regression across the corpus, which
> the non-negotiables forbid, so it is written up in BLOCKERS.md and the finding instead.

## The txt

| | |
|:--|:--|
| Measured | **2026-12-23 01:02** |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **235** (96.3%) |
| Failing at least one check | **9** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 6 documents |

## Subagents

| Agent | Sent to find | Deployed | Landed | Took |
|:--|:--|--:|--:|--:|
| `openA-03` | is 18_displacement measuring displacement or matchin | 01:05 | 01:05 | not recorded |
| `openB-01` | what trHeight schedule tracks an arbitrary pitch in  | 01:05 | 01:05 | not recorded |

## Timing

| | |
|:--|:--|
| Slot window | 23:58 → running · 1h 07m |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 85 |
| Longest silence | **50.2 min** — from 00:01:34, after `attempt.py: recording an attempt` |
| Silences over 2 min | 3 |
| Time with no tool call | **56 min of 66 = 85%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **9 min** | `###` |
| measure or build - a conversion, screen or compile writes no beacon | **48 min** | `#################` |
| record - attempt, handoff, class rows | **4 min** | `##` |
| other - not attributed to a tool | **0 min** | `#` |

The unattributed row is 3 distinct beat(s) that matched no phase. They said:

- `fixer: dead claim cleared by a new claim - ran 48 min, last heartbeat`
- `landed separator-rPr fix + drive-sweep; Google clean 21->26`
- `open:bank-statement-5-pages -> kept`
## Best results this round

| Document | Before | After | Change | Google, every applicable check |
|:--|--:|--:|--:|:--|
| `415_inline_images` | 89.04 | 0.00 | -89.04 | 41/42, failing 18_displacement |
| `checkbox-acroform-08` | 59.75 | 0.32 | -59.43 | 39/42, failing 17_matched_runs, 18_displacement |
| `601_fillable_admission_form` | 52.39 | 0.00 | -52.39 | 38/42, failing 17_matched_runs, 18_displacement |
| `one-page-rotated-180-degrees` | 81.64 | 43.32 | -38.32 | 42/47, failing 18_displacement, 43_within_10pt_x |
| `411_nested_xobject_transforms` | 31.05 | 0.00 | -31.05 | 39/42, failing 04_chars_missing, 17_matched_runs |

## Next run

**Live stage now: B - the pending list.** Google refused 0, LibreOffice refused 0 of 244, pending 167. Read from the store by this report, not from HANDOFF.

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 167 item(s) you can close - run pending.py and take them in its order before the class below. READ FIRST: FINDINGS/22DEC-THE-ROW-IS-A-FOOTER-AT-180PT-PLUS-A-DROPPED-TOP-GAP-PLUS-035PT-A-LINE-22DEC-fixer.md. Row 1 (open:balance-sheet-and-profit-loss) is now attempt 3 of 3 and its three mechanisms are separated and measured: the foot band is -180 pt (the FOOTERGAP shave, refuted as a standalone arm on 22 Dec), page 2 starts 40 pt high (the dropped page-top gap), and both pages' pitch is 0.35 pt per line loose. Line counts are IDENTICAL (173 vs 173) so this is not a flow-length defect. Pay them in the order pitch -> top gap -> foot; the pitch term is measurable on one document in one Drive round trip with gcheck --tag <new> --suffix <new> --keep, so do not spend a corpus conversion before it moves the exported PDF's per-line dy.

> **1 item(s) parked** — each carries what was tried and what would re-open it; see the top of `HANDOFF.md`.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*

```

Written by report.py from committed files only. Every number above is read from
ROUND.json, RUN.json, ATTEMPTS.json, benchmarks/DEFECT-CLASSES.md, benchmarks/RANKING.csv
and benchmarks/RANKING-BASELINE.csv - never remembered, never estimated.
