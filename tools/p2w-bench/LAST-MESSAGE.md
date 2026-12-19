# P2W Fixer - Run Report

**19 Dec 2026 · slot 07:17 → 08:21 IST · 1h 04m**

> **legal-indian-court-03** improved — 71.38 → 71.50. Corpus ratchet clean across 244 documents.

## The run in one block - STAGE A, one measured arm landed, no row closed

**Stage A.** The two refusal counts decide it and both were read from the tool that owns them
(`gverify.py --report`): **Google refused 3 of 244**, **LibreOffice refused 0 of 244**. Neither is
zero, so no pending row and no new class was taken, and none was.

**Clean, Google first and LibreOffice beside it:**

    Google      13 pass every check offered, 3 refused (page count), 244 of 244 current on 76ea28c21e01ef34
    LibreOffice 68 pass every check offered, 0 refused

**Landed: one patch, and it is the arm the 06:16 relay measured and left uncommitted.**
`PATCHES/spacer-last-sheet-floor-19DEC.patch` -> `DocxWriter.java`: a page whose own ink leaves less
paper than one line box (240 tw) gives up exactly the shortfall from its LAST table spacer's
`w:before`. Committed `f8e22bf28`, pushed.

    041122-Account_Opening_Form           Google 12 -> 11   LibreOffice 9 -> 9   24/47 -> 24/47
    Account_Opening_Form_Fillable_filled  Google 12 -> 11   LibreOffice 9 -> 9   22/47 -> 22/47
    Prakashan_Print_Fidelity_Handbook     Google 11         LibreOffice 10      byte-identical

The 12th sheet - 0 words, 0 characters, the 1 pt margin column only - is gone on both forms. The
refusal does NOT clear (source 9, Google now 11) and is not claimed to.

**Radius 2 of 244, by byte proof.** `grestamp.py --prove` on a HEAD build and this build, every zip
entry by content: unchanged 242, changed 2. The 242 verdicts were carried with `grestamp.py --stamp`,
the two that moved were rendered through Drive and collected.

**The gate refused this arm for debt it did not cause.** `regress.py --check` named eleven documents
moving the debt; all eleven are byte-identical between the two builds. `RANKING.csv` was last published
at `7b38fcc0f`, and the one engine commit since - `5b83db014`, the sz=2 revert - never published its
LibreOffice cost. All eleven justified in `DEBT-JUSTIFIED.json` on that byte proof and frozen with
`--freeze-debt`; the mechanism is written up in `BLOCKERS.md`.

**Attempts: 3 this slot, 1 kept (attempt 202 on `00_page_count`, 2 of 244 moved), 0 rows closed.**
One patch landed; `PATCHES/19DEC-page-fit-WIP-does-not-reach-the-goal.patch` is still unlanded and not
usable.

**What remains, measured this run.** The docx-level fit now reaches **10, not 9**: the Annexure fits one
sheet and a **blank sheet** appears behind it (0 words, last ink 16.2 pt), and the second surplus page
is the Instruction's 143-word tail on a page ending at 733.1 of 842. The next construct is the
page-break carrier after a table that ends within one line box of the sheet's last rule -
`FINDINGS/19DEC-AFTER-THE-SPACER-FLOOR-THE-DOCX-FIT-REACHES-10-AND-THE-SURPLUS-IS-A-BLANK-SHEET-relay.md`.

**Two agents, both recorded.** One returned nothing usable (its sandbox held no copy of the
repository and it said so rather than invent line numbers). The other located the blank sheet on the
fitted build in the bytes: `body[402]`, the 26-anchor furniture paragraph whose `w:line="1" exact` is
a fiction Google clamps to ~4.93 pt - and the arm that follows from it was built and measured:
merging all 8 page-break paragraphs into the one before them gives **Google 11, unchanged**. Inert on
this build, because the spacer floor already removed the sheet it names.

**Pending 201** - untouched, because Stage A is not finished.

## Clean count

| | |
|---|---:|
| **Documents clean in Google** | **13** |
| Why this line exists | a probe that refutes a patch is measurement, not progress - this is the number that says whether a document became usable |
| **1 check from clean** | **49** documents - one class fix finishes each outright |
| 2 checks from clean | 44 documents |
| 3 or more | 135 documents |

## Progress

| Check-instances passing | **9693** of 10498 (92.3%) on 241 documents |
| Check-instances still failing | **805** |
| Kept attempts vs documents clean | **14** classes with a kept attempt, **13** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **0** of those 13 were scored on the full 47-check set; the other 13 carry a verdict from an older, smaller set |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| **Self-check** | **7 disagreement(s)** - .txt age: measured 17.0 h ago vs nothing re-measures it on a schedule; gverify engines: 1 engine over the 24 row(s) that are not this tree's document vs 220 row(s) are the tree's document and were measured for it; gverify-lo engines: 1 engine over the 233 row(s) that are not this tree's document vs 11 row(s) are the tree's document and were measured for it |
| Document-moves this run | **2** — 3 attempt(s), 1 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **37** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-122.57%** — mean 6.71 → 14.94 |
| Regressions | **143** (a rise over 0.05 on share5) — legal-indian-court-03, product-catalogue-code-left-price-right, script-tamil-01 |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **13** of the **241** re-measured on this engine - **0** of the 241 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Fixed - LibreOffice proxy | 10 of the 243 compared - a renderer the user does not open |
| Not scored - page count did not match | **3** of the 244 gverify saw - a document that drew the wrong number of pages cannot be compared line by line, and it is a defect, not a pass |
| Moved but still open | **27** — improved, not fixed |
| Classes solved | 0 of 38 clear — 38 class(es) still have an OPEN document |
| The rotation says | `18_displacement` - the run chose `00_page_count` by hand instead |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 07:22 | **reverted** | 0/244 | SEVEN ARMS, THREE REFUTATIONS, NO LANDING. Every Google number below is Google's own export of locally built bytes through gpage-local.py (upload -> convert -> export -> PyMuPDF); every LibreOffice nu |
| 07:35 | **reverted** | 0/244 | DISPLACED ANCHOR CARRIER: MEASURED, THEN REFUTED AS A FIX. Sub-agents (the attempt's own words, agent count trimmed): agreed: Google's page 8 carries no text and no page number |
| 08:08 | **kept** | 2/244 | the last-sheet spacer floor: a page whose own ink leaves less than one line box (240 tw) gives up the shortfall from its LAST table spacer's w:before. Google 12 -> 11 on both Account Opening Forms, Li |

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

## The txt

| | |
|:--|:--|
| Measured | **2026-12-18 15:22** - 17.0 h old; nothing re-measures this on a schedule; run `txt_gate.py --score 60` |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **233** (95.5%) |
| Failing at least one check | **11** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 6 documents |

## Subagents

| Agent | Sent to find | Deployed | Landed | Took |
|:--|:--|--:|--:|--:|
| `pagesite-map-01` | map the writer's page/segment layout model for a gat | 08:14 | - | - |

## Timing

| | |
|:--|:--|
| Slot window | 07:17 → 08:21 · 1h 04m |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 169 |
| Longest silence | **7.1 min** — from 08:14:10, after `pending.py: reading the pending gate` |
| Silences over 2 min | 9 |
| Time with no tool call | **35 min of 64 = 56%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **2 min** | `#` |
| build - compiling the engine | **16 min** | `######` |
| fix - diagnose and change the engine | **9 min** | `###` |
| measure or build - a conversion, screen or compile writes no beacon | **21 min** | `########` |
| record - attempt, handoff, class rows | **7 min** | `###` |
| other - not attributed to a tool | **1 min** | `#` |

The unattributed row is 8 distinct beat(s) that matched no phase. They said:

- `00_page_count -> reverted`
- `fixer released`
- `score-slice: slice 1 starting, 102 to go`
## Best results this round

| Document | Before | After | Change | Google, every applicable check |
|:--|--:|--:|--:|:--|
| `415_inline_images` | 89.04 | 0.00 | -89.04 | 41/42, failing 18_displacement |
| `checkbox-acroform-08` | 59.75 | 0.32 | -59.43 | 40/42, failing 18_displacement, 51_field_values |
| `601_fillable_admission_form` | 52.39 | 0.00 | -52.39 | 39/42, failing 18_displacement, 23_line_pitch |
| `one-page-rotated-180-degrees` | 81.64 | 43.32 | -38.32 | 42/47, failing 18_displacement, 43_within_10pt_x |
| `411_nested_xobject_transforms` | 31.05 | 0.00 | -31.05 | 39/42, failing 04_chars_missing, 17_matched_runs |

## Next run

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 201 item(s) you can close - run pending.py and take them in its order before the class below. STAGE A. Google refused 3 of 244, LibreOffice 0 of 244, all 244 current on 4c4ab5349244b4f2 - [page-count] is the only legal row. THE THREE: 041122-Account_Opening_Form (12 for 9), Account_Opening_Form_Fillable_filled (12 for 9), Prakashan_Print_Fidelity_Handbook (11 for 10). MEASURED 19 Dec relay, on the shipped bytes, Google numbers from Google's own export: (1) w:cantSplit IS INERT - stripped from all 88 rows: Google 12 unchanged and the export's text identical page by page on all 12, LibreOffice 9 unchanged. The recorded arm reading 'cantSplit OFF -> 11/12/11, LO 8/8/10' DOES NOT REPRODUCE; do not build on it. (2) THE BLANK LAST PAGE IS A TRAILING SPACER, and the '~2 pt collapse' claim is WRONG: -40 twips (2 pt) leaves Google at 12 with p12 still empty; -120 twips (6 pt) gives 12 -> 11 on BOTH forms with LibreOffice 9 -> 9 and no other page moving (p11 ink 789.6 -> 783.6, exactly the 6 pt). The shortfall is between 2 and 6 pt, above 18_displacement's clamp(0.35*size,1.5,4.5), so the rule must be measured on the other 41 checks and on the full corpus - that is the next arm, and it is worth one page on two documents, never 9. (3) PRAKASHAN IS NOT A PAGE-COUNT ROW: Google's import of our .docx carries 11,693 of its 29,331 characters (60% text loss) and 480 images in place of 1,280 drawings. Do not arm on its page count until that loss is explained; the test is to export the same file with the media parts removed and compare the surviving character count. (4) STILL TRUE from earlier runs: the break-run charge is refuted; the anchor charge buys 11 and costs 8 documents a check; font family names are not the wrap count; nine explicit page breaks lock Prakashan at 10 in LibreOffice. FINDING: FINDINGS/THE-BLANK-LAST-PAGE-IS-A-SPACER-AND-THE-SEGMENTS-ARE-THE-REAL-DEBT-19DEC-relay.md

> **1 item(s) parked** — each carries what was tried and what would re-open it; see the top of `HANDOFF.md`.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*

  written to tools/p2w-bench/REPORT.md - commit it, so the report survives the run
