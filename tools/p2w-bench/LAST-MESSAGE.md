# STAGE A — the pod was cold, the measurement is now current on 244 of 244, three arms measured through Google (0 cleared), three instrument defects fixed

slot 23:19 -> running IST. Claimed at 23:19 with `round.py --claim-fixer`; no force-release was needed
and none was made.

**Stage A, and the two refusal counts that decide it: Google refused 9, LibreOffice refused 0.** Because
a Google refusal stands, the only row HARD RULE 0 permits is `[page-count]`, and that is the only row
this run worked. Google is primary; LibreOffice is the second gate and it is at zero.

**The pod was cold when the slot was claimed, so getting the measurement current was the first work.**
No corpus, no JDK, no engine classes: `gverify.py --report` read `8 verified | 0 pass every check
offered | 8 refused` out of 244, because 236 verdicts could not be compared to the engine in the tree,
and OWNERSHIP §4b makes re-measuring the corpus the only work in that state.

    corpus-fetch.sh                     corpus: 244 PDFs, 244 scored in RANKING.csv, 0 missing
    jdk-fetch.sh                        java at /scratch/work/.p2w-jdk/jdk/bin/java
    build-engine.sh                     engine built - ConvertAll ready (7s)
    corpus-convert.py --ensure -j 4     244 converted in 1.6 min - cached for engine 19282927258e6ed6
    gverify.py --report                 244 verified | 13 pass every check offered | 222 fail at least one | 9 refused (page count)
                                        current against 19282927258e6ed6: google 244 of 244, libreoffice 244 of 244
    pagecount.py                        Google refused 9, LibreOffice refused 0, refused by both 0, Google-only 9

**Google clean 13 of 244.** `gverify.py --matrix` reads LibreOffice 68 and Google 13 pass-every-check,
and that table says of itself that it is stale (`measured on 7cef7b3b4a2da27c`, `tree now
19282927258e6ed6`), so those two figures are a comparison across engines and neither is a current
count. The only current Google figure this run has is the 13 above, taken after the corpus was rebuilt
on the engine in the tree.

**Three arms built, converted, and measured through Google Docs. None cleared a document. All reverted.**

**Arm 1 — `paraMarkOnePt`, 0 of 9.** The engine collapses a paragraph with `w:line="1"
w:lineRule="exact"`, and its own comments say Google does not implement `exact`, which is why most
emission sites also write a 1 pt paragraph mark. Two cell sites did not: 1062 collapsed paragraphs
across 139 documents carried no mark size. Engine `921a8c9819f06ce9`, 53 of 244 `word/document.xml`
changed, and all nine refusals measured (`p2w-parmark16dec-relay`, suffix `pm16r`):

| document | src | HEAD | arm |
|---|---:|---:|---:|
| `041122-Account_Opening_Form` | 9 | 12 | **12** |
| `Account_Opening_Form_Fillable_filled` | 9 | 12 | **12** |
| `Prakashan_Print_Fidelity_Handbook` | 10 | 12 | **12** |
| `eq-matrix-05` | 1 | 2 | **2** |
| `itr-computation-with-slab-table` | 1 | 2 | **2** |
| `300_prescription_rx` | 1 | 2 | **2** |
| `330_cad_drawing_sheet` | 1 | 2 | **2** |
| `price-list-right-aligned-amounts` | 1 | 2 | **2** |
| `script-devanagari-heavy-08` | 1 | 2 | **2** |

`041122` lost 577 paragraph-mark line boxes and not one sheet. So Google already collapses an empty
paragraph, and the surplus sheets of `eq-matrix-05` (38 empties, 531.86 pt of surplus block), `041122`
(172) and `Fillable` (194) are not made of them. That closes the family.

**Arm 2 — the multi-sheet cell box, 0 of 1.** The `googleBoxTw` arm at `DocxWriter.java:9983` was
widened from `ctx.autoPage &&` to `(ctx.autoPage || docSourcePages > 1) &&`, so a multi-sheet source
takes Google's own cell box the way a rewritten page already does. Engine `15efaf5442d417e6`, 2 of 244
changed: `Prakashan_Print_Fidelity_Handbook` and `324_loan_amortisation_schedule`. Google: Prakashan
**12 -> 12**, `324_loan_amortisation_schedule` 7 = its source count, no regression. `041122` and
`Fillable` did not change at all — the arm's own bounds (`googleBoxTw <= rowLineTw`,
`cellBeforeTw + googleBoxTw > rowHeightTw`) never hold on their cells, so this construct cannot reach
the two 9-sheet forms.

**Arm 3 — the same with the empty cell included, byte-identical.** Dropping `!cell.isEmpty()` from that
predicate changed the corpus by **nothing**: the same 2 of 244 documents, `041122` and `Fillable` still
untouched. So the empty-cell term is inert here and it is the arm's bounds, not its empty-cell
exclusion, that stop it. No Google measurement was taken because the bytes are the bytes already
measured.

**Reverted, and the tree is clean.** Engine back to `19282927258e6ed6`, corpus reconverted,
`corpus-convert.py --status` reads `cache verified: 12 of 12 sampled documents are byte-identical to a
fresh conversion`, and `regress.py --check` reads **PASS** on the full corpus (`161 document(s) frozen`,
`txt: no document worse than baseline`, `3 movement(s), every one justified`, `google-safe: no construct
Google ignores has spread`). Attempts 90, 91 and 92 recorded against `00_page_count`, all `reverted`.

**Three instrument defects found and fixed, each on a proof, none of them a loosened detector.**

1. `pagecount.py` marked all nine refusals `STALE` on their `engine` field, while
   `sha256(word/document.xml)` of the tree build of `300_prescription_rx` is `a553f8f6e3cd2c6a…` — the
   exact hash the record carries. Same document, same render, same page count. `gverify.py` already
   states that rule; the table contradicted it and told every run to re-measure nine documents it had
   already measured.
2. `attempt.py` could not record the row HARD RULE 0 orders: its page-count exemption lifted the
   attempt-count gate but not the queue gate, so the run got `admitted (OWNERSHIP.md 4.1)` and then
   `refused: PENDING FIRST - 57 row(s) in the queue and '00_page_count' is not one of them`. The same
   defect BLOCKERS.md recorded on 15 Dec. Now closed, narrowly: page-count only, only while a refusal
   stands, inert once both counts read zero.
3. `report.py`'s self-check counted `engine` stamps and called two a sum across builds, on the same day
   `gverify.py` read 244 of 244 current. It now counts the split over the rows that are not the tree's
   document, and it surfaced a number that was invisible before: 8 of the 244 Google rows are not this
   build's bytes — the scanned hand-note/scan set — so their verdict is inherited, not re-measured.
   236 of 244 are byte-identical to the tree's document.

**What remains, and where the count is stuck.** 9 Google and 0 LibreOffice refusals to zero, then
`pending.py`'s 159 rows, then 243 of 244 clean on both renderers. `041122`, `Fillable` (both 9 -> 12) and
`Prakashan` (10 -> 12) are 5 of the 9 refusals, they are the only multi-sheet ones, and every construct
in this repository is scoped to a one-sheet source (`autoScopeOk()`, `DocxWriter.java:288`) because the
auto construct took `041122` from 12 to 13. Arms 2 and 3 are the first two aimed at them and both were
stopped by the arm's own bounds rather than by the page. The next step is the one the second agent
found and this run did not have the slot left to build: the per-page rewrite at `DocxWriter.java:2472`
is gated on `googleExtraTwSeen > 0`, and `041122`'s page 7 carries 0 tw of `w:before` (82 tw `w:line`,
16649 tw `w:trHeight`), so that page is never rewritten and no cell arm can fire on it.

# P2W Fixer - Run Report

**16 Dec 2026 · slot 23:19 → running IST · 32 min**


# P2W Fixer - Run Report

**16 Dec 2026 · slot 23:19 → running IST · 32 min**


## Clean count

| | |
|---|---:|
| **Documents clean in Google** | **13** |
| Why this line exists | a probe that refutes a patch is measurement, not progress - this is the number that says whether a document became usable |
| **1 check from clean** | **0** documents - one class fix finishes each outright |
| 2 checks from clean | 0 documents |
| 3 or more | 8 documents |

## Progress

| Check-instances passing | **9452** of 10226 (92.4%) on 235 documents |
| Check-instances still failing | **774** |
| Kept attempts vs documents clean | **13** classes with a kept attempt, **0** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **0** of those 0 were scored on the full 47-check set; the other 0 carry a verdict from an older, smaller set |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| **Self-check** | **6 disagreement(s)** - gverify engines: 1 engine over the 8 row(s) that are not this tree's document vs 236 row(s) are the tree's document and were measured for it; gverify-lo engines: 1 engine over the 8 row(s) that are not this tree's document vs 236 row(s) are the tree's document and were measured for it; oldest Google stamp: 2026-12-15T16:01:44 (26 h ago) vs the oldest verdict in the store is a day or more old |
| Document-moves this run | **0** — 3 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **41** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-107.34%** — mean 6.71 → 13.92 |
| Regressions | **135** (a rise over 0.05 on share5) — legal-indian-court-03, product-catalogue-code-left-price-right, script-tamil-01 |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **13** of the **235** re-measured on this engine - **0** of the 235 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Fixed - LibreOffice proxy | 11 of the 243 compared - a renderer the user does not open |
| Not scored - page count did not match | **9** of the 244 gverify saw - a document that drew the wrong number of pages cannot be compared line by line, and it is a defect, not a pass |
| Moved but still open | **30** — improved, not fixed |
| Classes solved | 0 of 37 clear — 37 class(es) still have an OPEN document |
| The rotation says | `18_displacement` - the run chose `00_page_count` by hand instead |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 23:37 | **reverted** | 0/9 | paraMarkOnePt: every w:pPr carrying w:line="1" w:lineRule="exact" with no pPr/rPr gets <w:rPr><w:sz w:val="2"/><w:szCs w:val="2"/></w:rPr>, so a collapsed paragraph declares a 1pt paragraph mark inste |
| 23:50 | **reverted** | 0/1 | multi-sheet cell box: the googleBoxTw arm at DocxWriter.java:9983 widened from 'ctx.autoPage &&' to '(ctx.autoPage // docSourcePages > 1) &&', so a multi-sheet source gets Google's own cell box on a s |
| 23:50 | **reverted** | 0/1 | multi-sheet cell box, empty cell included: the same widening as the attempt before it, plus '!cell.isEmpty()' dropped from the predicate, so the box the writer declares 1 twip for an empty cell (DocxW |

## Why nothing moved, in this run's own words

*(not written. This run did not put its reasoning in `/tmp/why-nothing-moved.md`, so the only answer to "why did nothing move" is the table above - and a table of attempts is not a diagnosis. That absence is itself the finding.)*

### The run before this one said

>

## The txt

| | |
|:--|:--|
| Measured | **31 min ago** |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **233** (95.5%) |
| Failing at least one check | **11** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 6 documents |

## Subagents

*No subagent was recorded this run.* If one worked, it was not recorded with handoff.py --agent-add, so the next run cannot see it and this row cannot count it.

## Timing

| | |
|:--|:--|
| Slot window | 23:19 → running · 32 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 40 |
| Longest silence | **5.2 min** — from 23:44:41, after `heartbeat from a run that does not hold fixer: relay: attempt 2 - the ` |
| Silences over 2 min | 8 |
| Time with no tool call | **29 min of 30 = 95%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **4 min** | `###` |
| fix - diagnose and change the engine | **8 min** | `#######` |
| other - not attributed to a tool | **16 min** | `############` |

The unattributed row is 9 distinct beat(s) that matched no phase. They said:

- `relay: corpus fetched (244), JDK installed, building engine`
- `relay: built the paraMarkOnePt arm (collapsed paragraphs get a 1pt mark)`
- `relay: measuring the paraMarkOnePt arm through Google`
## Best results this round

| Document | Before | After | Change | Google, every applicable check |
|:--|--:|--:|--:|:--|
| `415_inline_images` | 89.04 | 0.00 | -89.04 | 41/42, failing 18_displacement |
| `checkbox-acroform-08` | 59.75 | 0.32 | -59.43 | 40/42, failing 18_displacement, 51_field_values |
| `600_reviewed_invoice_with_annotations` | 63.08 | 8.22 | -54.86 | 40/44, failing 18_displacement, 23_line_pitch |
| `601_fillable_admission_form` | 52.39 | 0.00 | -52.39 | 39/42, failing 18_displacement, 23_line_pitch |
| `one-page-rotated-180-degrees` | 81.64 | 43.32 | -38.32 | 42/47, failing 18_displacement, 43_within_10pt_x |

## Next run

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 158 item(s) you can close - run pending.py and take them in its order before the class below. STAGE A is still the only work: Google refused 9, LibreOffice refused 0 - read live off gverify.py --report on engine 7cef7b3b4a2da27c, 244 of 244 measured. The 15 / 6 that stood here until now was written 14 Dec and no tool produced it after that. A w:before SHAVE CLEARS 6 OF THE 9 to their source page count (15 Dec, Drive, unique tag per arm): script-devanagari-heavy-08 and price-list-right-aligned-amounts at 20 pt, 300_prescription_rx and 330_cad_drawing_sheet at 120 pt, itr-computation-with-slab-table and eq-matrix-05 at 240 pt; 041122 / Fillable / Prakashan each lose one surplus sheet 12 -> 11 and plateau. REFUTED ON THE PIXEL LEG - share5 1.69 -> 47.36 on script-devanagari-heavy-08, 23.67 -> 38.79 on eq-matrix-05, five of six worse. Do not re-run it unchanged; see FINDINGS/15DEC-W-BEFORE-SHAVE-CLEARS-6-OF-9-GOOGLE-REFUSALS-WITH-THE-DOSE-TABLE-fixer.md and SPILL-DOSE.json. THE UNTRIED ARM WITH NO PIXEL COST: 300_prescription_rx at 60 pt had a second sheet with NO text block on it - a counter, not a sheet. gverify.py --report already flags such a page as EMPTY. NO MODEL-SIDE SCOPE EXISTS FOR A DOSED SHAVE: 52 of 244 documents sit within 500 tw of their budget and 45 of them are not refused. DO NOT RE-MEASURE OR RE-BUILD THE atLeast ARM - IT IS REFUTED ON THE FULL CORPUS. Measured 14 Dec on 243 documents against a clean-HEAD control build (patch FINDINGS/patches/atleast-reader-face-guard-13DEC-fixer.patch, applied, engine rebuilt, 244 converted, 243 scored; then app/ reverted, rebuilt, 244 converted, 243 scored again on the same pod): 81 documents WORSE on share5 and 24 better, 138 unchanged. The Indic families still take the absolute declaration (script-devanagari-heavy-08 1.69->47.62, script-kannada-05 8.47->50.81, script-telugu-03 3.67->42.70, script-bengali-02 2.84->40.34, script-malayalam-06 5.29->34.38), and so do Latin documents nowhere near an Indic face (electricity-bill 28.83->41.67, mobile-bill 29.56->41.26, purchase-order 18.44->29.14, mutual-fund-statement 19.50->32.61), so the reader-face table does not gate the construct and moving its constant is not the fix. The arm's Google half is real (6 refusals cleared, 0 Google document worse, 13 Dec) and its LO half costs 81 documents: that is a trade, not a patch. THE NEXT ATTEMPT IS TO SCOPE IT TO THE PAGES THE ENGINE'S OWN MODEL SAYS OVERFLOW, the way the landed 6fc88ecea scoped the auto line box (ctx.autoPage / googleLineExcessTw, 121 of 244 carrying it, share5 moved 0 of 243). Read FINDINGS/THE-ATLEAST-READER-FACE-ARM-COSTS-81-DOCUMENTS-MEASURED-ON-A-CLEAN-HEAD-CONTROL-14DEC-fixer.md before touching this class. CONTROL TABLE IS FREE: a clean build of HEAD reproduces benchmarks/RANKING.csv byte-identically on all 243 rows (only STATE.json ran_at moved, verdict 'OK: no regressions against baseline'), so the committed table IS the clean-HEAD control and only the arm needs measuring. A full leg costs 91 s to convert at -j 4 plus about 20 min to score 243 at ~5 s a document. FIXED THIS RUN: p2w.py's soffice retry re-entered itself with no depth cap, so a truncated .docx retried every 1 s until the deadline and spent two whole measurement budgets on one file (0 documents measured in two passes of --budget 210). It is now depth-capped at one, as its own comment always said; a document that survives both attempts is logged as unrendered. A conversion killed at the 300 s call limit leaves truncated .docx behind - check zip validity before trusting a corpus build.

> **1 item(s) parked** — each carries what was tried and what would re-open it; see the top of `HANDOFF.md`.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*
