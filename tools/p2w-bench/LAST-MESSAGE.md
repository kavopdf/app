# P2W Fixer - Run Report

**15 Dec 2026 · slot 20:20 → running IST · 1h 17m**

> **3 document(s)** improved this run, but the run did not commit benchmarks/RANKING.csv, so the report cannot name them.

## Clean count

| | |
|---|---:|
| **Documents clean in Google** | **5** |
| Clean on an engine that is not in the tree | **8** - not counted above, and not this engine's number |
| Why this line exists | a probe that refutes a patch is measurement, not progress - this is the number that says whether a document became usable |
| **1 check from clean** | **13** documents - one class fix finishes each outright |
| 2 checks from clean | 8 documents |
| 3 or more | 31 documents |

## Progress

| Check-instances passing | **2277** of 2481 (91.8%) on 57 documents |
| Check-instances still failing | **204** |
| Kept attempts vs documents clean | **13** classes with a kept attempt, **5** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **0** of those 5 were scored on the full 47-check set; the other 5 carry a verdict from an older, smaller set |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| **Self-check** | **5 disagreement(s)** - gverify engines: 2 engines: cfc62ded2403cb34=184, 7cef7b3b4a2da27c=60 vs a store must hold one engine, or every count is a sum across builds; gate snapshot: taken 2026-12-07 17:06 (197 h ago) vs the gate is answering with a snapshot older than two days; run window: RUN.json says this run began at 20:20 vs TIMELINE.jsonl records the claim at 20:02, so the window was reset and the duration is short |
| Document-moves this run | **3** — 4 attempt(s), 2 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **41** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-107.34%** — mean 6.71 → 13.92 |
| Regressions | **135** (a rise over 0.05 on share5) — legal-indian-court-03, product-catalogue-code-left-price-right, script-tamil-01 |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **5** of the **57** re-measured on this engine - **178** of the 235 scored are still on an older engine, and **8** of those were clean on the engine they were measured with |
| Who re-measures them | the **:20 gverify** cron, up to 60 documents a run - about **3** run(s) for the 178 outstanding. Until then "fixed" means fixed on an engine that is not this one |
| Fixed - LibreOffice proxy | 11 of the 243 compared - a renderer the user does not open |
| Not scored - page count did not match | **9** of the 244 gverify saw - a document that drew the wrong number of pages cannot be compared line by line, and it is a defect, not a pass |
| Moved but still open | **30** — improved, not fixed |
| Classes solved | 0 of 37 clear — 37 class(es) still have an OPEN document |
| The rotation says | `18_displacement` - the run chose `00_page_count` by hand instead |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 20:20 | **reverted** | 0/3 | page-count row, STAGE A (Google 9 refused of 146 measured, LO 3 of 244). Two Account Opening Forms: the cell paragraph is given the room its merged block needs (guard :9537 and per-paragraph inset :9950 use the cellWrapLines 0.5em bound instead of the first line's extent) and a sub-2 pt cell paragra |
| 21:10 | **reverted** | 1/3 | page-count row, STAGE A. THE LINE BOX IS A PAIR. A reader lays a proportional line as descent(line above) + ascent(this line); the writer charged one 1.15 em constant, so a mixed Latin/Devanagari line (measured 1.477 em: Devanagari over Latin = 0.408 + 1.069) was charged 1.15 and the page drifted +1 |
| 21:37 | **kept** | 1/3 | LO floored-pair error bar (aa50d61): 47 tw per floored pair charged to the decision only where the estimate calls the page FIT. 78_mixed_english_devanagari_line LO 2->1 (source 1), share5 68.11->67.24 |
| 21:37 | **kept** | 2/3 | in-cell wrap arm (88337c4): a cell's depth is its WRAPPED line count. 041122-Account_Opening_Form 10->9 and Account_Opening_Form_Fillable_filled 10->9 in LibreOffice, source 9. Blast radius 9 of 244. |

## Why nothing moved, in this run's own words

*(not written. This run did not put its reasoning in `/tmp/why-nothing-moved.md`, so the only answer to "why did nothing move" is the table above - and a table of attempts is not a diagnosis. That absence is itself the finding.)*

## The txt

| | |
|:--|:--|
| Measured | **9 min ago** |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **233** (95.5%) |
| Failing at least one check | **11** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 6 documents |

## Subagents

| Agent | Sent to find | Deployed | Landed | Took |
|:--|:--|--:|--:|--:|
| `00_pA-03` | why the two Account Opening Forms render one page to | 20:56 | - | - |

## Timing

| | |
|:--|:--|
| Slot window | 20:20 → running · 1h 17m |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 249 |
| Longest silence | **11.4 min** — from 20:21:11, after `fixer claimed the slot` |
| Silences over 2 min | 5 |
| Time with no tool call | **38 min of 77 = 50%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **3 min** | `#` |
| build - compiling the engine | **6 min** | `##` |
| fix - diagnose and change the engine | **7 min** | `##` |
| measure or build - a conversion, screen or compile writes no beacon | **51 min** | `###############` |
| record - attempt, handoff, class rows | **4 min** | `#` |
## Best results this round

| Document | Before | After | Change | Google, every applicable check |
|:--|--:|--:|--:|:--|
| `415_inline_images` | 89.04 | 0.00 | -89.04 | 41/42, failing 18_displacement |
| `checkbox-acroform-08` | 59.75 | 0.32 | -59.43 | 40/42, failing 18_displacement, 51_field_values |
| `600_reviewed_invoice_with_annotations` | 63.08 | 8.22 | -54.86 | 40/44, failing 18_displacement, 23_line_pitch |
| `601_fillable_admission_form` | 52.39 | 0.00 | -52.39 | 39/42, failing 18_displacement, 23_line_pitch |
| `one-page-rotated-180-degrees` | 81.64 | 43.32 | -38.32 | 42/47, failing 18_displacement, 43_within_10pt_x |


## What this slot changed, and what it measured

**`aa50d61` - the LO floored-pair error bar.** `loAutoDeficitTw` charges each auto paragraph on its
own: exact in isolation, 47 tw (2.34 pt) light per FLOORED PAIR. On `78_mixed_english_devanagari_line`
the estimate read 163 tw of slack where LibreOffice laid a page 77 tw over the sheet. The residual is
now charged to the decision, and only to a page the estimate calls FIT. LibreOffice 2 pages -> 1,
source 1; share5 68.11 -> 67.24; blast radius 1 of 244 by `word/document.xml`.

The scoping was paid for by a measurement. Unconditional, the arm also fired on
`table-of-contents-dot-leaders` (31 floored fragments, estimate 3018 tw over, renders at its source
page count): the extra 705 tw spilled past the foot line's own gap, pushed that paragraph below the
0.04-of-the-sheet foot-band test, `footPart()` stopped moving it into the section footer and the
footer became body text. That is a latent defect in the arm as it stood, and it is written into the
commit.

**`88337c4` - a cell's depth is its WRAPPED line count.** Two arms, both of which can only reduce
height: an in-cell `w:ind w:left` that leaves the reader less measure than the text needs is clamped,
and a cell whose wrapped lines overrun its row pays out of its own paragraph gaps. The existing
`textOverflows` guard needs `cellRTw()`, and on `041122-Account_Opening_Form` the table pass recorded
no right edge for any cell of any table, so a 9452 tw indent in a 10636 tw cell - 59.2 pt of measure
for 230 characters at 10 pt - was written untouched. LibreOffice 10 pages -> 9 on both Account
Opening Forms, source 9; blast radius 9 of 244, the other 235 byte-identical to HEAD.

**Google is not cleared by that patch, and this report says so out loud.** Measured through Drive on
this engine, both forms still come back at 12 pages for 9, and `Prakashan_Print_Fidelity_Handbook` at
12 for 10 - the same as before the commit. The two forms' LibreOffice score moved 98.65 -> 99.02,
which `DEBT-JUSTIFIED.json` already authorises for this page-count class; they remain refused in
Google, which is the renderer that matters, and they are not clean.

**The measurement was brought up to date, both legs, whole corpus.** `OWNERSHIP.md` 4b: a number is
only true for the engine it was measured on, and the Google half carried 104 rows from an older
engine when this slot took it. Google page count: 244 of 244 measured through Drive with `gpage-all.py`
(upload-from-URL of release `p2w-15dec-88337c4`, copy-to-Doc, export PDF, count), 0 unmeasured, the
`.docx` hash of every input committed beside it. The nine refused: `041122-Account_Opening_Form`
9->12, `Account_Opening_Form_Fillable_filled` 9->12, `Prakashan_Print_Fidelity_Handbook` 10->12,
`300_prescription_rx` 1->2, `330_cad_drawing_sheet` 1->2, `eq-matrix-05` 1->2,
`itr-computation-with-slab-table` 1->2, `price-list-right-aligned-amounts` 1->2,
`script-devanagari-heavy-08` 1->2.

## A trap this run walked into and out of

`ConvertOne` does not run `_merge_carriers`; the corpus path does. A single-document probe therefore
produces different bytes from the corpus on any document carrying carrier paragraphs - 179 of them
folded on `041122-Account_Opening_Form` - and two `ConvertOne` runs agree with each other, so the
wrong answer is self-consistent. This run was one merge call away from reporting that the pod's
prebuilt corpus was not a HEAD build. Written up as
`FINDINGS/CONVERTONE-SKIPS-THE-CARRIER-MERGE-15DEC-agent.md`.

## Next run

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 210 item(s) you can close - run pending.py and take them in its order before the class below. STAGE A is still the only work, and the tool that owns each number now says GOOGLE REFUSED 9 of 244 (whole corpus, this engine, measured through Drive and committed as benchmarks/GOOGLE-PAGES-88337C4.json) and LIBREOFFICE REFUSED 0 of 244 (gverify --lo-stale, 244 of 244 re-measured on the tree engine). The LibreOffice half of the stage is finished; what is left is Google-only, and six of the nine are one-page documents Google answers with two. DO NOT RE-MEASURE OR RE-BUILD THE atLeast ARM - IT IS REFUTED ON THE FULL CORPUS. Measured 14 Dec on 243 documents against a clean-HEAD control build (patch FINDINGS/patches/atleast-reader-face-guard-13DEC-fixer.patch, applied, engine rebuilt, 244 converted, 243 scored; then app/ reverted, rebuilt, 244 converted, 243 scored again on the same pod): 81 documents WORSE on share5 and 24 better, 138 unchanged. The Indic families still take the absolute declaration (script-devanagari-heavy-08 1.69->47.62, script-kannada-05 8.47->50.81, script-telugu-03 3.67->42.70, script-bengali-02 2.84->40.34, script-malayalam-06 5.29->34.38), and so do Latin documents nowhere near an Indic face (electricity-bill 28.83->41.67, mobile-bill 29.56->41.26, purchase-order 18.44->29.14, mutual-fund-statement 19.50->32.61), so the reader-face table does not gate the construct and moving its constant is not the fix. The arm's Google half is real (6 refusals cleared, 0 Google document worse, 13 Dec) and its LO half costs 81 documents: that is a trade, not a patch. THE NEXT ATTEMPT IS TO SCOPE IT TO THE PAGES THE ENGINE'S OWN MODEL SAYS OVERFLOW, the way the landed 6fc88ecea scoped the auto line box (ctx.autoPage / googleLineExcessTw, 121 of 244 carrying it, share5 moved 0 of 243). Read FINDINGS/THE-ATLEAST-READER-FACE-ARM-COSTS-81-DOCUMENTS-MEASURED-ON-A-CLEAN-HEAD-CONTROL-14DEC-fixer.md before touching this class. CONTROL TABLE IS FREE: a clean build of HEAD reproduces benchmarks/RANKING.csv byte-identically on all 243 rows (only STATE.json ran_at moved, verdict 'OK: no regressions against baseline'), so the committed table IS the clean-HEAD control and only the arm needs measuring. A full leg costs 91 s to convert at -j 4 plus about 20 min to score 243 at ~5 s a document. FIXED THIS RUN: p2w.py's soffice retry re-entered itself with no depth cap, so a truncated .docx retried every 1 s until the deadline and spent two whole measurement budgets on one file (0 documents measured in two passes of --budget 210). It is now depth-capped at one, as its own comment always said; a document that survives both attempts is logged as unrendered. A conversion killed at the 300 s call limit leaves truncated .docx behind - check zip validity before trusting a corpus build.

> **1 item(s) parked** — each carries what was tried and what would re-open it; see the top of `HANDOFF.md`.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*
