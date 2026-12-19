# P2W Fixer - Run Report

**19 Dec 2026 · slot 06:58 → 07:36 IST · 38 min**

**Stage A.** `gverify.py --report` at the end of this run:

    244 verified | 13 pass every check offered | 228 fail at least one | 3 refused (page count)
    current against the engine in the tree (4c4ab5349244b4f2): google 244 of 244, libreoffice 244 of 244
    refused (page count), both gates: google 3 of 244, libreoffice 0 of 244

| | Google (primary) | LibreOffice (secondary) |
|:--|--:|--:|
| **Clean — pass every check offered** | **13 of 244** | **68 of the 241 documents paired with Google** |
| Refused — page count differs from the source | **3 of 244** | **0 of 244** |
| Current on the engine in the tree | 244 of 244 | 244 of 244 |

The three Google refusals are the same three as at claim: `041122-Account_Opening_Form` (renders 12,
source 9), `Account_Opening_Form_Fillable_filled` (12 / 9), `Prakashan_Print_Fidelity_Handbook`
(11 / 10). **No refusal was cleared and no document became clean.** Pending is 201 rows, untouched —
Stage A forbids taking one.

## What landed

One commit, `a3e96fe1a`, on `main`:

**`19DEC-pagefit.py` was shaving two clean, non-refused documents.** `page_fit` splits the body at
explicit `w:br type="page"` breaks, so a segment is a page. On a document with **no** page break the
whole flow is one segment and the fit shaved a two-page document against one page's budget:

    59_landscape_mixed_portrait              1 segment, model 27624 tw of a 16398 tw sheet  ->  840 tw shaved
    landscape-page-inside-portrait-document  1 segment, model 43178 tw                      -> 3757 tw shaved

Neither document is refused, which is the tell. The budget was also read once for the whole document,
so a landscape section was measured against a portrait height. Fixed: budget per section from that
section's own `w:pgSz`, a segment takes the tightest sheet it touches, and the fit **refuses when the
document has no explicit page break** because then the pages are implicit and the model has no
boundaries. Measured after the fix over all 244 documents: `page_fit` fires on **2** (the two Account
Opening Forms, 2641 and 2651 tw), `margin_drop` fires on the same **2**, and both clean documents now
shave 0.

That commit also carries the three docx-level arm tools this run measured with
(`19DEC-variant.py`, `19DEC-breakrpr.py`, `19DEC-brkbefore.py`) and the write-up
`FINDINGS/19DEC-SEVEN-ARMS-THREE-REFUTATIONS-AND-THE-IMPLICIT-PAGE-DEFECT-19DEC-fixer.md`.

**No engine patch is in hand.** The one narrow recipe that exists now (margin-drop + page-fit, 2
documents, both already refused) was measured but not written into `DocxWriter`: it buys one page on
each form and does not reach the source's 9, and this run could not have verified a Java
implementation against the full-corpus score inside its own measurements.

## The dose table, measured in Google this run

Every Google number is Google's own export of bytes built in this sandbox — platform `upload` →
convert to a Google Doc → export PDF → PyMuPDF page count, one Drive document per arm, each deleted by
the tool's own `finally`. Every LibreOffice number is this pod's `soffice` on the same bytes.
**18 Google renders of 18 distinct arms.**

| arm | 041122 | Fillable twin | LibreOffice |
|:--|--:|--:|--:|
| HEAD — control (reproduces the store's 12) | 12 | 12 | 9 |
| margin-drop + page-fit | 11 | 11 | 9 |
| margin-drop + row-diffusion + page-fit | 10 | 10 | 9 |
| break-run rPr only (224 runs) | 11 | — | 9 |
| rPr + margin-drop + row-diffusion + page-fit | 10 | — | 9 |
| rPr + that + `pageBreakBefore` fold | 10 | — | 9 |
| rPr + `pageBreakBefore` fold | 11 | — | 9 |
| the above at budget 16278 (−6 pt safety) | 10 | — | 9 |
| the above + fold including the table case | 10 | — | 9 |

Source is 9. **No arm reaches it.** Five different arms stop at 10, which is what says the last sheet
is not the construct any of them touches.

## What the row learned — three refutations, all measured

1. **The surplus blank sheet is not the break paragraph.** Folding every pure-break paragraph into
   `pageBreakBefore` (8 folds, 0 break paragraphs left) leaves p8 blank at 11.2 pt and moves the
   Instruction table to p9: 10 pages either way. A fold that removes the break paragraph cannot
   remove the blank sheet.
2. **A safety margin buys nothing.** Fitting to 16278 tw shaves 33.5 pt more than 16398 and moves
   page 7 from 837.4 to 833.7 pt — 3.7 pt for 33.5 pt. Under `hRule="atLeast"` a row is laid at
   `max(declaration, content)`, so every arm aimed at `w:trHeight` is aiming at the half of the row
   that is not laying it. The cell's `w:before` (89,222 tw across the form's 681 cell paragraphs) is
   the lever.
3. **The break-run rPr charge is real and is the construct `7b38fcc0f` was reverted for.** 12 → 11 in
   Google, LibreOffice unchanged at 9 — not inert, contrary to attempt 199, because this arm touches
   **224 runs**, not the 8 break runs: every anchor-carrier paragraph has the same shape. Blast radius
   **234 of 244**, and it was reverted for costing 8 documents a check. One page on a still-refused
   document does not pay for that.

## Attempts

| | |
|:--|:--|
| Attempts recorded on `00_page_count` | 2 by this run (attempts **202** and **203**, both `reverted`, 0 of 244 moved) — 4 in the slot with the `:10` relay's two lead attempts |
| Google renders taken | 18, over 18 distinct arms |
| LibreOffice renders taken | 9 |
| Rows closed | 0 |
| Refusals cleared | 0 |
| Documents made clean | 0 |

## What remains, in order

1. **Write margin-drop + page-fit into `DocxWriter`.** It is now a 2-document change — measured, not
   argued — and it takes both Account Opening Forms from 12 to 11 in Google with LibreOffice at 9.
   It is the first arm of the recipe and the only one with a small enough blast radius to re-measure.
2. **The last sheet on both forms needs the cell-side shave.** `w:trHeight` moves the page by a tenth
   of what it moves the declaration; the cell's `w:before`+`w:line` is what lays those rows. The
   deficit is about 8 pt on a 24-row table.
3. **Do not spend another arm on the break paragraph, and do not reach for row-diffusion** (136
   documents) or the rPr charge (234 documents) to buy one page on two documents.
4. `Prakashan_Print_Fidelity_Handbook` was not worked this run. Its surplus is `SECTION 06`'s
   multiscript table, per the 18 Dec finding, and `page_fit` shaves 0 tw on it.

## Run

Claimed 06:58 IST, released 37 minutes later. No minute count and no deadline; the run ended
where the measurements did.

## ADDENDUM — the blank sheet is a displaced anchor carrier, and moving it is not the fix

Two sub-agents were deployed on this run's own measurements; one was given only Google's export PDF,
the other only the corpus `.docx`, and they agree:

- Google's page 8 carries **no text and no page number** — my earlier "blank page carrying only the
  page number" reading was wrong; the 11.2 pt of "ink" is a 2.25 pt space span. What page 8 carries is
  **26 rasterised images at their original page-7 coordinates**: the frame rectangles, the 14
  one-pixel column verticals and the 9 header marks.
- All 26 anchors live in **one** body-level paragraph, the second paragraph *after* the Annexure table.
  That segment's flow is 17010 + 80 + 1 = **17091 tw against an A4 box of 16838 tw**, so the carrier's
  1-twip exact line box starts 252 tw (12.6 pt) below the foot of the sheet, Google starts a new sheet
  for it, and its page-relative anchors draw on that sheet.
- It is the **only** segment in the document whose page-relative carrier is not first. Segs 5 and 6 are
  also overfull and do not displace, because a carrier at flow offset 0 is on the sheet before the
  overflow.

**The obvious repair was measured and refuted.** `19DEC-carrierfront.py` moves every body-level
page-relative carrier to the front of its own segment — no coordinate, no z-order and no text changes:

| arm | 041122 | Fillable twin | Prakashan | LibreOffice |
|:--|--:|--:|--:|--:|
| HEAD (control) | 12 | 12 | 11 | 9 / 9 / 10 |
| carrier to the front of its page | 12 | 12 | **12** | 9 / 9 / 10 |

Nothing on the two forms and **Prakashan costs a page**. The carrier shows the overflow, it does not
cause it: the table in front of it is 17010 tw (850.5 pt) against an 841.9 pt box — 8.6 pt too tall on
its own, which Google absorbs by compressing the row rules upward. Move the carrier and the table's
last rows take the new sheet instead.

So the remaining work on this row is **8.6 pt of cell-side height on a 24-row table**, out of the
cell's `w:before`+`w:line` — not out of `w:trHeight`, not out of the carrier, not out of the break
paragraph.


## Progress

| Check-instances passing | **9693** of 10498 (92.3%) on 241 documents |
| Check-instances still failing | **805** |
| Kept attempts vs documents clean | **14** classes with a kept attempt, **13** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **0** of those 13 were scored on the full 47-check set; the other 13 carry a verdict from an older, smaller set |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| **Self-check** | **6 disagreement(s)** - .txt age: measured 16.3 h ago vs nothing re-measures it on a schedule; gverify engines: 1 engine over the 24 row(s) that are not this tree's document vs 220 row(s) are the tree's document and were measured for it; gverify-lo engines: 1 engine over the 233 row(s) that are not this tree's document vs 11 row(s) are the tree's document and were measured for it |
| Document-moves this run | **0** — 4 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **41** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-107.56%** — mean 6.71 → 13.94 |
| Regressions | **135** (a rise over 0.05 on share5) — legal-indian-court-03, product-catalogue-code-left-price-right, script-tamil-01 |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **13** of the **241** re-measured on this engine - **0** of the 241 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Fixed - LibreOffice proxy | 11 of the 243 compared - a renderer the user does not open |
| Not scored - page count did not match | **3** of the 244 gverify saw - a document that drew the wrong number of pages cannot be compared line by line, and it is a defect, not a pass |
| Moved but still open | **30** — improved, not fixed |
| Classes solved | 0 of 38 clear — 38 class(es) still have an OPEN document |
| The rotation says | `18_displacement` - the run chose `00_page_count` by hand instead |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 07:00 | **lead** | 1/None | LAST-SHEET SPACER FLOOR (not landed: the docx table is not measured on this engine). A page must leave 240 tw (12 pt) below its own last ink; if not, the page's last table spacer gives up exactly the |
| 07:01 | **lead** | 1/None | Same arm as page-count:041122-Account_Opening_Form - last-sheet spacer floor 240 tw. 1819 -> 1668, Google 12 -> 11, LO 9 -> 9, still refused at 11 for 9. Not landed: the docx table is not measured on |
| 07:22 | **reverted** | 0/244 | SEVEN ARMS, THREE REFUTATIONS, NO LANDING. Every Google number below is Google's own export of locally built bytes through gpage-local.py (upload -> convert -> export -> PyMuPDF); every LibreOffice nu |
| 07:35 | **reverted** | 0/244 | DISPLACED ANCHOR CARRIER: MEASURED, THEN REFUTED AS A FIX. Two sub-agents, one given only Google's export PDF and one only the corpus .docx, agreed: Google's page 8 carries no text and no page number |

## Why nothing moved, in this run's own words

*(not written. This run did not put its reasoning in `/tmp/why-nothing-moved.md`, so the only answer to "why did nothing move" is the table above - and a table of attempts is not a diagnosis. That absence is itself the finding.)*

### The run before this one said

>
>
>

## The txt

| | |
|:--|:--|
| Measured | **2026-12-18 15:22** - 16.3 h old; nothing re-measures this on a schedule; run `txt_gate.py --score 60` |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **233** (95.5%) |
| Failing at least one check | **11** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 6 documents |

## Subagents

| Agent | Sent to find | Deployed | Landed | Took |
|:--|:--|--:|--:|--:|
| `geneA-01` | measure from the two PDFs which element spills off G | 07:35 | - | - |
| `geneB-01` | attribute from the .docx alone which paragraph owns  | 07:35 | - | - |

## Timing

| | |
|:--|:--|
| Slot window | 06:58 → 07:36 · 38 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 66 |
| Longest silence | **18.1 min** — from 07:04:33, after `pending.py: reading the pending gate` |
| Silences over 2 min | 3 |
| Time with no tool call | **32 min of 38 = 86%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **3 min** | `##` |
| build - compiling the engine | **2 min** | `##` |
| fix - diagnose and change the engine | **24 min** | `##################` |
## Best results this round

| Document | Before | After | Change | Google, every applicable check |
|:--|--:|--:|--:|:--|
| `415_inline_images` | 89.04 | 0.00 | -89.04 | 41/42, failing 18_displacement |
| `checkbox-acroform-08` | 59.75 | 0.32 | -59.43 | 40/42, failing 18_displacement, 51_field_values |
| `600_reviewed_invoice_with_annotations` | 63.08 | 8.22 | -54.86 | 40/44, failing 18_displacement, 23_line_pitch |
| `601_fillable_admission_form` | 52.39 | 0.00 | -52.39 | 39/42, failing 18_displacement, 23_line_pitch |
| `one-page-rotated-180-degrees` | 81.64 | 43.32 | -38.32 | 42/47, failing 18_displacement, 43_within_10pt_x |

## Next run

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 203 item(s) you can close - run pending.py and take them in its order before the class below. STAGE A. Google refused 3 of 244, LibreOffice 0 of 244, all 244 current on 4c4ab5349244b4f2 - [page-count] is the only legal row. THE THREE: 041122-Account_Opening_Form (12 for 9), Account_Opening_Form_Fillable_filled (12 for 9), Prakashan_Print_Fidelity_Handbook (11 for 10). MEASURED 19 Dec relay, on the shipped bytes, Google numbers from Google's own export: (1) w:cantSplit IS INERT - stripped from all 88 rows: Google 12 unchanged and the export's text identical page by page on all 12, LibreOffice 9 unchanged. The recorded arm reading 'cantSplit OFF -> 11/12/11, LO 8/8/10' DOES NOT REPRODUCE; do not build on it. (2) THE BLANK LAST PAGE IS A TRAILING SPACER, and the '~2 pt collapse' claim is WRONG: -40 twips (2 pt) leaves Google at 12 with p12 still empty; -120 twips (6 pt) gives 12 -> 11 on BOTH forms with LibreOffice 9 -> 9 and no other page moving (p11 ink 789.6 -> 783.6, exactly the 6 pt). The shortfall is between 2 and 6 pt, above 18_displacement's clamp(0.35*size,1.5,4.5), so the rule must be measured on the other 41 checks and on the full corpus - that is the next arm, and it is worth one page on two documents, never 9. (3) PRAKASHAN IS NOT A PAGE-COUNT ROW: Google's import of our .docx carries 11,693 of its 29,331 characters (60% text loss) and 480 images in place of 1,280 drawings. Do not arm on its page count until that loss is explained; the test is to export the same file with the media parts removed and compare the surviving character count. (4) STILL TRUE from earlier runs: the break-run charge is refuted; the anchor charge buys 11 and costs 8 documents a check; font family names are not the wrap count; nine explicit page breaks lock Prakashan at 10 in LibreOffice. FINDING: FINDINGS/THE-BLANK-LAST-PAGE-IS-A-SPACER-AND-THE-SEGMENTS-ARE-THE-REAL-DEBT-19DEC-relay.md

> **1 item(s) parked** — each carries what was tried and what would re-open it; see the top of `HANDOFF.md`.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*
