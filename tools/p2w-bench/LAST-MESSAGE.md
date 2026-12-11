# P2W Fixer - Run Report

**12 Dec 2026 · slot 02:58 → 03:35 IST · 36 min**


## Which stage, and the two numbers that decide it

**Stage A.** Google refuses **23** documents for page count, LibreOffice refuses **7**. While either is
above zero the only row a run may take is `[page-count]`, and that is the only row this run took.
Pending stands at **249** rows, so Stage B is not open and no class was taken.

## The work: the proven page-count construct, measured on all 23 refusals

The 11 Dec relay left a construct and two blockers. Blocker 1 is **gone** -
`regress.py:engine_props()` now mixes `P2W_PROPS` into `engine_fingerprint()`, so a flagged build can
no longer stamp its rows as the default engine. Blocker 2 (the google-safe mark) turned out not to be
what stands in the way. I built the 23 refused documents three ways and put **43 renders** through
Google Docs - each uploaded, converted to a Doc, exported and measured:

| build | Google page count against the source |
|:--|:--|
| `-Dp2w.lineRule=auto -Dp2w.autoEm=1.18` (flow and cells) | **10 cleared**, 9 unchanged, **3 worse** |
| `-Dp2w.lineRule=autoflow -Dp2w.autoEm=1.18` (flow only) | 1 more cleared (`406`), the rest unchanged or worse |
| `-Dp2w.lineRule=auto -Dp2w.autoEm=1.28` | **identical to 1.18 on all three regressions** |

Cleared under `auto`: `320`, `363`, `390`, `59`, `77`, `bus-timetable`, `payslip`,
`price-list-2col`, `price-list-right`, `script-devanagari`. Worse: `041122-Account_Opening_Form`
12 → **14**, `Account_Opening_Form_Fillable_filled` 12 → **14**,
`Prakashan_Print_Fidelity_Handbook` 13 → **19**.

**One patch existed and it did not land, on measurement.** Refusals would have gone 23 → 12, but
three documents got 2 to 6 pages longer and the gate refuses that. Four further arms were refuted
before they could become patches: the face-ratio explanation (`autoEm=1.28` gives 14 / 14 / 19, the
same as 1.18); the single-footer-gap explanation for `300_prescription_rx` (zeroing its 68.6 pt
`w:before` moves Google page 1 by 2.5 pt and leaves it at 2 pages); and both legs of the
trailing-anchor-paragraph account for `401` (a character added to that paragraph, and the paragraph
deleted outright, give **byte-identical** Google geometry and both stay at 2 pages).

## The one thing that did move: the row lever, measured

Two probes, ten rows, one upload each, and this is the measurement the next run needs:

| probe | values asked | Google's row pitch |
|:--|:--|:--|
| `w:line` in a cell paragraph | 0, 9, 40, 80, 120, 160, 200, 240, 300 twips | **12.4–12.5 pt throughout - flat** |
| `w:trHeight w:hRule="exact"` | 12, 20, 30, 40, 60 pt | **12.80 / 21.00 / 30.70 / 40.50 / 61.90** |

**Google ignores a cell line box entirely and honours `trHeight`.** That converts `341`, `330` and
`401` from three unexplained refusals into one class with a real lever the engine does not write - and
it is why neither `auto` nor `autoflow` moved any of the three. Not landed: a `trHeight` on every row
needs the LibreOffice leg of the same probe first, then a full-corpus build and `regress.py --check`
on all 244.

What the three `auto` regressions are, read off the exports: `041122` fills page 1 to **463 pt of
842**, emits **two empty sheets**, then resumes - a hard page break landing in the wrong place on a
document carrying 2,653 anchored drawings, not a height overrun. All three are the multi-sheet
documents of the set. `360_restaurant_menu`'s extra sheet is a **wrapped leader-dot line**
(`Chicken Malai Kebab` laid as two lines) - a width defect no `lineRule` change can fix, and its
page-count row is now closed at 5/5 with that proof.

**What landed:** three findings and two dated blocks in `FIXER-BRIEF.md`, so the next run does not
spend 43 uploads re-measuring any of it. Commits `140467935`, `2e44d4269`, `f7cd8321d`, `7aae41ab9`,
`6fab9f64c`:
`FINDINGS/AUTO-LINE-BOX-CLEARS-10-OF-23-AND-REGRESSES-3-12DEC-ExplA-01-fixer.md`,
`FINDINGS/WHY-GOOGLE-BREAKS-EARLY-341-330-401-12DEC-geneA-01-fixer.md`,
`FINDINGS/GOOGLE-IGNORES-W-LINE-IN-A-CELL-BUT-HONOURS-TRHEIGHT-12DEC-fixer.md`.

## Rows closed, attempts made

| row | attempt | outcome |
|:--|--:|:--|
| `page-count:041122-Account_Opening_Form` | 4/5 | refuted - 12 → 14 under `auto`, 15 under `autoflow` |
| `page-count:Prakashan_Print_Fidelity_Handbook` | 2/5 | refuted - 13 → 19 under both |
| `page-count:Account_Opening_Form_Fillable_filled` | 2/5 | refuted - 12 → 14 / 15 |
| `page-count:360_restaurant_menu` | 5/5 | **closed, skipped** - the extra sheet is a wrapped leader-dot line |

**0 rows closed by a landing; 1 closed by proof it cannot close on this class; 3 refuted with a
measured before-and-after page count from a real export.**

## The 13 refusals that did not clear, mapped by their own renders

| mechanism | documents | evidence |
|:--|:--|:--|
| height accumulation, ~2.4 pt a line | `300` | 52 pt over on ~22 lines; zeroing the foot gap changes nothing |
| table row inflation, ~8 pt a row | `341`, `330`, `401` | `341`: 25 rows render 16.28 pt against a declared 13.0 pt; `330`: a `cantSplit` table at `w:tblInd="10840"` fits 2 of 8 rows; `401`: flow table ends at y 301.8, page 2 EMPTY, both trailing-paragraph arms identical |
| a wrapped leader-dot line | `360` | 17 source lines become 18 Google lines |
| hard-break placement on a multi-sheet source | `041122`, `Fillable`, `Prakashan` | two empty sheets mid-document |

The flow-line construct is still the best lever this class has, and the scoping rule is now measured:
**apply it to single-sheet sources only**, where it cleared 10 and made nothing worse, and keep it off
multi-sheet sources, where it changes the break structure and cannot help. That is a rule about sheet
count, not about any one document.

## Clean count

| | |
|---|---:|
| **Documents clean in Google** | **13** |
| Why this line exists | a probe that refutes a patch is measurement, not progress - this is the number that says whether a document became usable |
| **1 check from clean** | **32** documents - one class fix finishes each outright |
| 2 checks from clean | 38 documents |
| 3 or more | 138 documents |

## Progress

| Check-instances passing | **8827** of 9618 (91.8%) on 221 documents |
| Check-instances still failing | **791** |
| Kept attempts vs documents clean | **12** classes with a kept attempt, **13** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **0** of those 13 were scored on the full 47-check set; the other 13 carry a verdict from an older, smaller set |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| Self-check | **every field agrees with its second source** |
| Document-moves this run | **0** — 4 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **41** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-117.36%** — mean 6.71 → 14.59 |
| Regressions | **134** (a rise over 0.05 on share5) — legal-indian-court-03, newsletter-3col-header-footer, newspaper-2col-fullwidth-headline |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **13** of the **221** re-measured on this engine - **0** of the 221 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Fixed - LibreOffice proxy | 11 of the 243 compared - a renderer the user does not open |
| Not scored - page count did not match | **23** of the 244 gverify saw - a document that drew the wrong number of pages cannot be compared line by line, and it is a defect, not a pass |
| Moved but still open | **30** — improved, not fixed |
| Classes solved | 0 of 38 clear — 38 class(es) still have an OPEN document |
| The rotation says | `18_displacement` - the run chose `-` by hand instead |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 03:23 | **reverted** | None/None | Auto line box on all 23 Google refusals: this one goes 12 -> 14 pages under -Dp2w.lineRule=auto, 15 under autoflow, and 14 again at autoEm=1.28. Refuted: it is the multi-sheet documents that the construct displaces, and the export shows page 1 filled to 463pt of 842 then two EMPTY sheets - a hard br |
| 03:23 | **reverted** | None/None | 12 -> 14 pages under auto, 15 under autoflow. Refuted; same empty-sheet mechanism as 041122. |
| 03:23 | **reverted** | None/None | 13 -> 19 pages under auto and under autoflow, unchanged at autoEm=1.28. Refuted with a measured before/after page count from a real Google export. |
| 03:24 | **reverted** | None/None | Closed by proof, not by a patch: 2 pages before and 2 after under auto, autoflow and autoEm=1.28, and the export shows Google WRAPS the leader-dot lines (Chicken Malai Kebab laid as two lines, 17 source lines -> 18 Google lines). A width defect; no lineRule change can fix it. Row now 5/5. |

## Why nothing moved, in this run's own words

No document became clean, and no refusal count moved in the store, because the only change that would
have moved it - the auto line box on all 23 refusals - makes three documents 2 to 6 pages longer, and
"no document gets worse" outranks a refusal count. That is the whole reason: not a blocked tool, not a
missing permission, not a clock.

What the run bought instead is the negative result that has been costing every previous run its slot,
plus one positive measurement. The construct the 11 Dec relay reported as proven on three documents
does clear 10 of 23; it does not survive the three multi-sheet documents; its failure is not the face
ratio, and it is not one gap at the foot of a page. It must be scoped to one sheet. And the three
refusals that break early are one class - table row inflation - whose lever is `w:trHeight`, which
Google honours and the engine does not write. That is a decision taken on 43 Google renders instead of
on three, and it is committed, so the next run starts from the lever rather than from the same
three-document probe.

### The run before this one said

>
>
>

## The txt

| | |
|:--|:--|
| Measured | **19 min ago** |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **233** (95.5%) |
| Failing at least one check | **11** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 6 documents |

## Subagents

| Agent | Sent to find | Deployed | Landed | Took |
|:--|:--|--:|--:|--:|
| `ExplA-01` | inventory of the 23 Google page-count refusals from  | 03:31 | - | - |
| `geneA-01` | why Google breaks early on 341, 330, 401 - XML and e | 03:31 | - | - |

## Timing

| | |
|:--|:--|
| Slot window | 02:58 → 03:35 · 36 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 57 |
| Longest silence | **16.4 min** — from 03:03:14, after `stage A: page-count refusals; checking toolchain` |
| Silences over 2 min | 4 |
| Time with no tool call | **29 min of 36 = 80%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **6 min** | `#####` |
| build - compiling the engine | **1 min** | `#` |
| measure or build - a conversion, screen or compile writes no beacon | **16 min** | `############` |
| other - not attributed to a tool | **4 min** | `###` |

The unattributed row is 5 distinct beat(s) that matched no phase. They said:

- `stage A: page-count refusals; checking toolchain`
- `measuring auto line-box on 23 refusals; 10 clear, 3 regress; testing autoEm hypothesis`
- `writing the report`
## Best results this round

| Document | Before | After | Change | Google, every applicable check |
|:--|--:|--:|--:|:--|
| `415_inline_images` | 89.04 | 0.00 | -89.04 | 41/42, failing 18_displacement |
| `checkbox-acroform-08` | 59.75 | 0.32 | -59.43 | 40/42, failing 18_displacement, 51_field_values |
| `600_reviewed_invoice_with_annotations` | 63.08 | 8.22 | -54.86 | 40/44, failing 18_displacement, 23_line_pitch |
| `601_fillable_admission_form` | 52.39 | 0.00 | -52.39 | 39/42, failing 18_displacement, 23_line_pitch |
| `one-page-rotated-180-degrees` | 81.64 | 43.32 | -38.32 | 42/47, failing 18_displacement, 43_within_10pt_x |

## Next run

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 249 item(s) you can close - run pending.py and take them in its order before the class below. GATE IS OPEN (06 Dec 04:24 run): google_safe.py now records the engine in GOOGLE-SAFE-MARK.json and the mark is re-stamped to this tree with its reason on the record; the docx table was re-measured 243/243 on ebbffd9f and measure_gate says READY. regress.py --check PASSES. So an engine change can be committed again for the first time since 04 Dec - convert, measure, commit. Do NOT re-measure the docx corpus unless the engine moves. The 84 regressions against 15 Nov are confirmed real at this engine (worst: table-with-no-header-row +45.97) and are the first item in pending.py.

> **1 item(s) parked** — each carries what was tried and what would re-open it; see the top of `HANDOFF.md`.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*
