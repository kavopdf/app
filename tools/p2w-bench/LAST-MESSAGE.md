# P2W Fixer - Run Report

**16 Dec 2026 · slot 21:55 → 22:49 IST · 53 min**


## Stage, and the two counts that decide it

**STAGE A.** Both refusal counts must read 0 before any other row may be taken.

    refused (page count), both gates: google 9 of 244, libreoffice 0 of 244

Google refused **9 of 244**, LibreOffice refused **0 of 244**. LibreOffice is already at zero, so the
whole of STAGE A is the nine Google refusals. The clean counts side by side, Google first: **Google
13** documents pass every check offered (primary), **LibreOffice 68** of the **235** compared (secondary - and that
half is one engine stale, which the matrix says itself; the LibreOffice *refusal* count of 0 is
current).

## In hand, and what landed

**No engine patch was in hand and none landed.** The arm built this run is refuted, and landing it
would have broken four documents that are clean today. One commit landed - a measurement and its
record, not an engine change:

    page-count: the advance-box arm measured on all 244 in Google clears 4 and breaks 4
                - closed, not landed          (+ attempt #88 on 00_page_count)

## This run's attempt: the advance-box arm, on all 244, refuted

Row `00_page_count` (`[page-count]`), attempt **#88**, outcome **reverted**, `moved 4`, `google 0`.

The 15 Dec run committed the scoped auto construct gated and OFF with one evidence gap: it had
rendered only the 13 refusals, never the ~170 one-sheet documents already page-count-clean. That gap
is closed **on all 244** here - the build's 244 `.docx` published as release assets and measured
through `gpage.py` in resumable chunks, cross-checked against `gpage-local.py` on three documents
with identical answers.

    -Dp2w.lineRule=auto -Dp2w.autoBox=advance -Dp2w.autoFirst=0 -Dp2w.autoScope=single
    210 of 244 word/document.xml changed; the 3 multi-sheet form documents byte-identical,
    so the one-sheet scope works exactly as designed

| | documents | Google |
|:--|:--|:--|
| cleared | 300_prescription_rx, eq-matrix-05, price-list-right-aligned-amounts, script-devanagari-heavy-08 | 2 -> **1** each |
| unchanged | 330_cad_drawing_sheet, itr-computation-with-slab-table | 2 -> 2 |
| unchanged, out of scope | 041122-Account_Opening_Form, Account_Opening_Form_Fillable_filled, Prakashan_Print_Fidelity_Handbook | 12 / 12 / 12 -> same |
| **broken** | **07_stamp_over_table, 360_restaurant_menu, 40_devanagari_shaping_font, newsletter-3col-header-footer** | **1 -> 2** each |

**Google refused 9 -> 9.** Four cleared, four broken, and the four broken ones are page-count-clean
at HEAD - documents a user can open correctly today would open at the wrong page count. All four
were re-measured on a second, independent Drive name (`--suffix b2`): same answers.

The reason is structural. Under `lineRule="auto"` Google ignores `w:line` and advances by its own
`r*size`, so the fixed 240 twips taken out of `w:before` cancels only near 10.4 pt text and drifts
**looser** at every other size. The arm is not one-directional, and the one-sheet scope removes the
multi-page amplification but not the per-line error.

### Attempt #89, after the diagnosis: the page budget is not the binding constraint

`-Dp2w.fitreserve=-1600` (a negative reserve **adds** 80 pt of page budget) built on those same two
documents, output compared by `sha256(word/document.xml)` against HEAD: **byte-identical on both**.
A property that changes no byte cannot move a page count, so the attempt fails at the build step and
no Google render was spent on it. Different value and different direction from the 15 Dec
`fitreserve=300` measurement; it closes "the reserve is the lever" for these two.

## Rows closed

**None.** One row advanced: `00_page_count` carries attempt #88 and the arm the register left open is
now closed as refuted, so no later run spends a slot rebuilding it.

## What remains

1. Nine Google refusals, unchanged: three multi-sheet forms (`041122` 12/9, `Fillable` 12/9,
   `Prakashan` 12/10) and six one-sheet documents at 2/1.
2. `330_cad_drawing_sheet` and `itr-computation-with-slab-table` - the two the arm did not move -
   were rendered at HEAD through Google and their surplus page **read**, not inferred: it is a
   **table band**, not an empty sheet. `330`'s page 2 carries the right-hand column of a CAD title
   block (five label/value pairs, y 23.6 -> 93.7, 76.7 pt of band); `itr`'s carries the last two rows
   of the computation table plus its header (y 18.2 -> 53.6, 35.5 pt). Both are real content, so no
   construct can be deleted to recover the page - the charge on the rows above has to come down by
   at least 76.7 pt and 35.5 pt respectively. Written up in
   `FINDINGS/16DEC-THE-TWO-SURPLUS-SHEETS-ARE-TABLE-BAND-OVERRUNS-NOT-EMPTY-SHEETS-fixer.md`.
3. The next arm must change what **Google lays**, not what the reader is asked to lay: a
   per-paragraph size guard that fires only where Google's advance is measurably equal to the
   declared box, or the reader-side fragment merge in
   `16DEC-SAME-BASELINE-FRAGMENT-MERGE-SPEC-agent.md`.
4. `pending.py` reads 159, none of it takeable while a Google refusal stands.

## Verified before and after

Built at the arm's props (engine `a450ed76b59ad22a`), 244 of 244 converted. The release asset's
`word/document.xml` sha256 differs from the HEAD build on every document cited, so each render is
attributable to the arm's bytes. After: engine back to the tree's own, corpus rebuilt, **0 of 244**
`.docx` differ from the pre-arm snapshot, `regress.py --check` **PASS** on the full corpus,
`google-safe` PASS.

## One correction to the pipeline's own record, made this run

The window above is this run's real one. Before it, `RUN.json` still carried the **previous** run's
window (20:57 -> 21:32) and `report.py` printed it as this run's - the defect
`FINDINGS/RUN-WINDOW-RESETS-AND-THE-RUN-LOOKS-SHORT-11DEC-agent.md` names. `round.py --claim-fixer`
does not stamp `RUN.json`, so a report generated after a claim describes the run before it. The
record is corrected here; the writer that keeps doing it is named in `BLOCKERS.md`.

---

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
| **Self-check** | **7 disagreement(s)** - .txt age: measured 7.4 h ago vs nothing re-measures it on a schedule; gverify engines: 2 engines: 7cef7b3b4a2da27c=236, 19282927258e6ed6=8 vs a store must hold one engine, or every count is a sum across builds; gverify-lo engines: 2 engines: 7cef7b3b4a2da27c=236, 19282927258e6ed6=8 vs a store must hold one engine, or every count is a sum across builds |
| Document-moves this run | **0** — 2 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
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
| 22:30 | **reverted** | 1/244 | TWO ARMS, BOTH MEASURED ON THE ENGINE IN THE TREE. (A) The landed cell-box construct unscoped from ctx.autoPage (DocxWriter.java:9983, one conjunct deleted): REFUTED AT THE SITE with no upload - byte-identical output on 16 table-heavy documents including all six single-sheet refusals, because the 17 |
| 22:46 | **reverted** | 4/9 | THE ADVANCE-BOX ARM, MEASURED ON ALL 244 IN GOOGLE, IS A TRADE AND NOT A FIX. Built the 15 Dec arm (P2W_PROPS=-Dp2w.lineRule=auto -Dp2w.autoBox=advance -Dp2w.autoFirst=0 -Dp2w.autoScope=single) on the |

## Why nothing moved, in this run's own words

*(not written. This run did not put its reasoning in `/tmp/why-nothing-moved.md`, so the only answer to "why did nothing move" is the table above - and a table of attempts is not a diagnosis. That absence is itself the finding.)*

## The txt

| | |
|:--|:--|
| Measured | **7.4 h ago** - nothing re-measures this on a schedule; run `txt_gate.py --score 60` |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **233** (95.5%) |
| Failing at least one check | **11** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 6 documents |

## Subagents

| Agent | Sent to find | Deployed | Landed | Took |
|:--|:--|--:|--:|--:|
| `00_pA-04` | where the surplus height of the 12-for-9 refusals co | 21:31 | - | - |
| `00_pB-02` | where the surplus height of the six single-sheet ref | 21:31 | - | - |

## Timing

| | |
|:--|:--|
| Slot window | 21:55 → 22:49 · 53 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 78 |
| Longest silence | **23.6 min** — from 22:09:34, after `corpus-slice: 6 of 6 converted` |
| Silences over 2 min | 5 |
| Time with no tool call | **41 min of 51 = 79%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **4 min** | `##` |
| build - compiling the engine | **8 min** | `####` |
| measure or build - a conversion, screen or compile writes no beacon | **35 min** | `###############` |
| record - attempt, handoff, class rows | **1 min** | `#` |
| other - not attributed to a tool | **0 min** | `#` |

The unattributed row is 4 distinct beat(s) that matched no phase. They said:

- `STAGE A: snapshotting HEAD corpus, about to build the advance-construct arm on all 244`
- `STAGE A: Google page counts for the advance-box arm, 244 documents`
- `fixer released (forced)`
## Best results this round

| Document | Before | After | Change | Google, every applicable check |
|:--|--:|--:|--:|:--|
| `415_inline_images` | 89.04 | 0.00 | -89.04 | 41/42, failing 18_displacement |
| `checkbox-acroform-08` | 59.75 | 0.32 | -59.43 | 40/42, failing 18_displacement, 51_field_values |
| `600_reviewed_invoice_with_annotations` | 63.08 | 8.22 | -54.86 | 40/44, failing 18_displacement, 23_line_pitch |
| `601_fillable_admission_form` | 52.39 | 0.00 | -52.39 | 39/42, failing 18_displacement, 23_line_pitch |
| `one-page-rotated-180-degrees` | 81.64 | 43.32 | -38.32 | 42/47, failing 18_displacement, 43_within_10pt_x |

## Next run

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 159 item(s) you can close - run pending.py and take them in its order before the class below. STAGE A is still the only work: Google refused 9, LibreOffice refused 0 - read live off gverify.py --report on engine 7cef7b3b4a2da27c, 244 of 244 measured. The 15 / 6 that stood here until now was written 14 Dec and no tool produced it after that. A w:before SHAVE CLEARS 6 OF THE 9 to their source page count (15 Dec, Drive, unique tag per arm): script-devanagari-heavy-08 and price-list-right-aligned-amounts at 20 pt, 300_prescription_rx and 330_cad_drawing_sheet at 120 pt, itr-computation-with-slab-table and eq-matrix-05 at 240 pt; 041122 / Fillable / Prakashan each lose one surplus sheet 12 -> 11 and plateau. REFUTED ON THE PIXEL LEG - share5 1.69 -> 47.36 on script-devanagari-heavy-08, 23.67 -> 38.79 on eq-matrix-05, five of six worse. Do not re-run it unchanged; see FINDINGS/15DEC-W-BEFORE-SHAVE-CLEARS-6-OF-9-GOOGLE-REFUSALS-WITH-THE-DOSE-TABLE-fixer.md and SPILL-DOSE.json. THE UNTRIED ARM WITH NO PIXEL COST: 300_prescription_rx at 60 pt had a second sheet with NO text block on it - a counter, not a sheet. gverify.py --report already flags such a page as EMPTY. NO MODEL-SIDE SCOPE EXISTS FOR A DOSED SHAVE: 52 of 244 documents sit within 500 tw of their budget and 45 of them are not refused. DO NOT RE-MEASURE OR RE-BUILD THE atLeast ARM - IT IS REFUTED ON THE FULL CORPUS. Measured 14 Dec on 243 documents against a clean-HEAD control build (patch FINDINGS/patches/atleast-reader-face-guard-13DEC-fixer.patch, applied, engine rebuilt, 244 converted, 243 scored; then app/ reverted, rebuilt, 244 converted, 243 scored again on the same pod): 81 documents WORSE on share5 and 24 better, 138 unchanged. The Indic families still take the absolute declaration (script-devanagari-heavy-08 1.69->47.62, script-kannada-05 8.47->50.81, script-telugu-03 3.67->42.70, script-bengali-02 2.84->40.34, script-malayalam-06 5.29->34.38), and so do Latin documents nowhere near an Indic face (electricity-bill 28.83->41.67, mobile-bill 29.56->41.26, purchase-order 18.44->29.14, mutual-fund-statement 19.50->32.61), so the reader-face table does not gate the construct and moving its constant is not the fix. The arm's Google half is real (6 refusals cleared, 0 Google document worse, 13 Dec) and its LO half costs 81 documents: that is a trade, not a patch. THE NEXT ATTEMPT IS TO SCOPE IT TO THE PAGES THE ENGINE'S OWN MODEL SAYS OVERFLOW, the way the landed 6fc88ecea scoped the auto line box (ctx.autoPage / googleLineExcessTw, 121 of 244 carrying it, share5 moved 0 of 243). Read FINDINGS/THE-ATLEAST-READER-FACE-ARM-COSTS-81-DOCUMENTS-MEASURED-ON-A-CLEAN-HEAD-CONTROL-14DEC-fixer.md before touching this class. CONTROL TABLE IS FREE: a clean build of HEAD reproduces benchmarks/RANKING.csv byte-identically on all 243 rows (only STATE.json ran_at moved, verdict 'OK: no regressions against baseline'), so the committed table IS the clean-HEAD control and only the arm needs measuring. A full leg costs 91 s to convert at -j 4 plus about 20 min to score 243 at ~5 s a document. FIXED THIS RUN: p2w.py's soffice retry re-entered itself with no depth cap, so a truncated .docx retried every 1 s until the deadline and spent two whole measurement budgets on one file (0 documents measured in two passes of --budget 210). It is now depth-capped at one, as its own comment always said; a document that survives both attempts is logged as unrendered. A conversion killed at the 300 s call limit leaves truncated .docx behind - check zip validity before trusting a corpus build.

> **1 item(s) parked** — each carries what was tried and what would re-open it; see the top of `HANDOFF.md`.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*
