# P2W Fixer — Run Report

**30 Dec 2026 · slot 18:19 → running IST · 19 min**



## Stage

| | |
|---|---:|
| Stage | **C** — new document fixing |
| Google refused (page count) | **0** of 244 |
| LibreOffice refused (page count) | **0** of 244 |
| GATE-SNAPSHOT.json | **CLEAR** — 68 frozen, 0 still open, 112 deferred |
| .txt | **243 of 244 clean** — the .txt goal is met |
| Patches in hand | **1 landed** (pipeline, Stage D) · 0 document patches |

## Clean count, both renderers, side by side

| | |
|---|---:|
| **Google Docs — clean, every applicable check** | **40** of 244 |
| **LibreOffice — clean, every applicable check** | **76** of 244 |
| Google refused / LibreOffice refused | 0 / 0 |
| Documents 1 check from clean | **50** — all 50 fail `18_displacement` and nothing else |
| Class that can alone produce a clean document | `18_displacement` (50). Every other check: **0** |

## What this run landed (Stage D, committed and pushed)

`tools/p2w-bench/classpick.py` — **the rotation may not leave the only class that can finish a
document.** Commit `2172dd214`.

At 18:20 `classpick.py` answered `suggest : 51_field_values`. That class has one document and that
document fails **23** checks: its SOLO (documents failing this check alone) is 0, so no fix of that
class can make a document clean. It got there because `18_displacement` is in the derived dead set
(three reverted attempts after its last landing), and the dead-class branch of `_pick` then took
"the next open name in the by_expected_fixes order" — 51_field_values at score 0.23 against
18_displacement's 12.86 — with no test of whether the class can finish anything. The `n == 0`
branch then held it for ever ("nothing recorded on it since … yet").

Three branches of `_pick` now prefer a class with SOLO > 0, and when every such class is spent they
return the spent one and say so instead of a class whose completion value is zero. Measured after
the change:

    suggest : 18_displacement
    because : 51_field_values (1 documents, .docx) has no document its check alone can finish
              (SOLO 0) ... moving to the class that can finish documents: 18_displacement,
              195 documents, 50 one check from clean

`tools/p2w-bench/test_rank.py`: **0 failure(s)**. `selfcheck.py --save`: exit 0 — no tool broken.

## What was tried (document work)

**Attempt 75 on `18_displacement` — arm 15 re-measured on the document the hypothesis is stated on.**
`HYPOTHESES.md` §18 says `303_discharge_summary`'s drift is "2.80 = 4 rows x 0.70"; attempt 44 had
measured arm 15 (the horizontal rule moved off `w:tblBorders/insideH` onto a per-cell `w:pBdr`) on
five *other* solo-18 documents and found it inert on all five. It had never been measured on 303.

Byte edit on the HEAD build (release `p2w-att75-arm15probe-30dec`, suffix `att75arm15probe`), one
live Google render:

| | HEAD | arm 15 |
|---|---:|---:|
| Google | 46/47 fail `18_displacement` | 46/47 fail `18_displacement` |
| LibreOffice | 47/47 | 47/47 |
| `n_out` / budget | 37 / 3 | **37 / 3** |
| `med_dy` | 15.0 pt | **12.0 pt** |
| `worst_dy` | 15.6 pt | **15.0 pt** |

`med_dy` fell by exactly **3.0 pt = 4 rows x 0.75**. The ruled-row charge is real and it is **3 of
the 15 pt** this document carries. The other 12 pt is already there at the table header (the first
out-run is `Medicine / Dose / Frequency / Duration` at +14.96), i.e. **above the table, not in it**:
the spacer before the table is `w:before=158` + `w:line=69 exact` = 11.35 pt, and the source gap
(heading bottom 263.06 → header text top 277.80) is 14.74 pt, which the engine's own 11.35 + 3.35
cell-before matches exactly. Google lays it ~12 pt taller.

**Verdict: arm 15 is refuted on the hypothesis' own proof document.** Recorded as attempt 75 in
`ATTEMPTS.json`; engine unchanged (`617f6a1e08ffe11c`); the Google store was restored to HEAD after
the probe. Finding: `FINDINGS/30DEC-18_DISPLACEMENT-ATT75-ARM15-ON-303-REMOVES-3-OF-15-PT-30DEC-fixer.md`.

Rows closed: **0**. Attempts: **1** (on `18_displacement`). Subagents deployed: **0** — the run's
blocker was a picker defect found and fixed in-slot, not a question needing a second reader.

## What remains

`18_displacement` — 195 documents fail it, 50 of them fail nothing else. It is the **only** class
that can produce a clean document; the other 34 checks alone→clean 0. The next run's measured
starting point is the spacer above the table (11.35 pt declared, ~24 pt laid by Google), not the
rules.

---

# P2W Fixer - Run Report

**30 Dec 2026 · slot 18:19 → running IST · 19 min**


## Clean count

| | |
|---|---:|
| **Documents clean in Google (every applicable check)** | **40** |
| **Clean - every check offered, derived by truthnow.py** | **40** of 244 |
| Engine the count describes | 617f6a1e08ffe11c |
| Age of that measurement | 202 min |
| Clean across **all** engines | **40** of 244 - the tree-engine number above plus 0 row(s) still carrying an older engine |
| **Documents clean in LibreOffice** | **76** on the engine in the tree, **76** across all engines, 0 refused |
| Why this line exists | a probe that refutes a patch is measurement, not progress - this is the number that says whether a document became usable |
| **1 check from clean** | **50** documents - one class fix finishes each outright |
| 2 checks from clean | 51 documents |
| 3 or more | 103 documents |

## Progress

| Check-instances passing | **9914** of 10639 (93.2%) on 244 documents |
| Check-instances still failing | **725** |
| Kept attempts vs documents clean | **57** classes with a kept attempt, **40** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **40** of those 40 were scored on the check code in the tree (sha1:7f52ee3e2); the other 0 carry a verdict from an older check code |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| Self-check | **every field agrees with its second source** |
| Restamp proof | 20 restamped row(s): 20 carry the word/document.xml this tree builds, so each verdict is true of this engine by the byte proof OWNERSHIP.md 4b allows |
| Queued for re-measure | gverify-lo: 6 row(s) on an older engine, queued for re-measure (238 current: 238 by the byte proof, the rest on the engine stamp because the document is not built on this pod); oldest Google verdict 2026-12-27T11:38:06 (74 h ago) |
| Document-moves this run | **0** — 1 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **33** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-118.90%** — mean 6.71 → 14.70 |
| Regressions | **148** (a rise over 0.05 on share5) — legal-indian-court-03, product-catalogue-code-left-price-right, script-tamil-01 |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **40** of the **244** re-measured on this engine - **0** of the 244 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Fixed - LibreOffice proxy | 11 of the 243 compared - a renderer the user does not open |
| Moved but still open | **22** — improved, not fixed |
| Classes solved | 0 of 35 clear — 35 class(es) still have an OPEN document |
| The rotation says | `18_displacement` - the run chose `-` by hand instead |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 18:35 | **reverted** | None/None | attempt 75 (30 Dec, this run): arm15 (insideH -> per-cell w:pBdr on each cell's last paragraph) re-measured on 303_discharge_summary - the one document whose drift HYPOTHESES.md calls exactly 4 ruled rows x 0.70 pt. Byte edit on the HEAD build (release p2w-att75-arm15probe-30dec, suffix att75arm15pr |

## Why nothing moved, in this run's own words

*(not written. This run did not put its reasoning in `/tmp/why-nothing-moved.md`, so the only answer to "why did nothing move" is the table above - and a table of attempts is not a diagnosis. That absence is itself the finding.)*

### The run before this one said

> # Why nothing moved this run
>
> Two attempts, both measured end to end in Google and LibreOffice, both reverted. Google clean
> stays 40 of 244; no document became clean.
>
> **Attempt 73 — the box-exact AUTO branch's 9.5 pt floor dropped.** The 30 Dec census of the 50
> documents that fail ONLY 18_displacement ranked 334_patent_document first (n_out 2 against a
> budget of 2, failing only the tail clause, worst_over_tolerance 10.58) and 9 of the 50 carry an
> auto-rule DejaVuSerif paragraph below 9.5 pt. Dropping the floor moved 20 of 244 documents.
> Measured in Google: 19 unchanged in checks, and 334_patent_document 41/42 -> 40/42 - it LOST
> 59_shape_anchor and its n_out went 2 -> 31. worst_dy fell on 9 documents (302 21.0->18.9, 303
> 15.6->13.9, 365 17.4->15.6, 370 10.7->10.1, 381 58.5->57.8, 340 47.0->36.1, 343 15.8->14.7, 350
> 710->637, 394 49.2->44.5) but n_out was unchanged on 17 of the 20, so the arm moves in the right
> direction and not far enough. LibreOffice: 334 40/42 -> 42/42, 340 +23_line_pitch, 343
> +59_shape_anchor, 350 lost 23_line_pitch. Google lost 1 check and gained 0: the floor was not
> what blocked those 9 documents.
>
> **Attempt 74 — the auto-page line over-read charge corrected.** A sub-agent instrumented the
> writer on 334_patent_document and found the page ledger over-reads by ~80 pt: spacingTw charges
> w:line="240" as 240 twips on a page the auto rewrite re-laid with lineRule="auto", where the
> reader lays the face's own box (1.15 * size). For sub-10.4 pt type that is 240 - em*size*20 twips
> a line of phantom page height, 1621 twips on 334, which pushes the model to 17268 tw against a
> 16836 budget, trips the squeeze ladder (f = 0.97146) and lands the last paragraph at 760.35 where
> the page drew 781.89 - Google -25.93 pt on its only failing check. Correcting the charge moved 35
> of 244 documents. Measured in Google: THREE DOCUMENTS BECAME PAGE-COUNT REFUSED
> (300_prescription_rx 45/47 ok -> refused, 332_bom_on_drawing 44/47 ok -> refused,
> 52_one_cm_margin_wide_body 40/42 ok -> refused) - the squeeze the correction removes was the only
> thing keeping those three on one sheet; 334_patent_document 41/42 -> 40/42 (lost 59_shape_anchor)
> and 382_architecture_diagram 40/42 -> 39/42; gains 350_question_paper +23_line_pitch,
> academic-paper-ieee-2col-abstract 39/47 -> 41/47, journal-2col-with-footnotes 38 -> 39,
> table-inside-two-column-page 45 -> 46. LibreOffice gained 18_displacement on 16_right_aligned,
> 22_invoice_four_columns, 394_map_with_legend and 403_crossword_puzzle. Zero documents became
> clean.
>
> What the next run should take from attempt 74: the over-read is real and its size is exact
> (240 - em*size*20 twips a line), but a page the model squeezes to fit is a page the renderer
> really does overflow, so the correction needs a scope that leaves a page that needed the squeeze
> alone - the over-read alone does not name the three documents that refuse (they are ordinary
> auto-rewritten pages with sub-10.4 pt type, the same shape as the 32 that did not).
>
> What the next run should take from attempt 73 and attempt 72: the box-exact arm's face table and
> size floor are both measured and both refuted, and the construct's first-line shift is
> one-directional, so no widening of it is landable without a per-paragraph direction guard.
>
> **After the revert — the margin scope, tested read-only.** `-Dp2w.debugFlow` on the patched build
> gives the corrected page sum as a fraction of the budget: 300_prescription_rx 94.5 % (refused),
> 332_bom_on_drawing 96.6 % (refused), 52_one_cm_margin_wide_body 89.9 % (refused),
> 334_patent_document 94.5 % (gained 18_displacement, lost 59_shape_anchor), 382_architecture_diagram
> 74.4 % (lost 59_shape_anchor). 300 and 334 sit at the same ratio and one refused while the other
> did not, so no margin threshold on the corrected sum separates them.
>
>
> # Why nothing moved this run
>
> Two attempts, both measured end to end in Google and LibreOffice, both reverted. Google clean
> stays 40 of 244; no document became clean.
>
> **Attempt 73 — the box-exact AUTO branch's 9.5 pt floor dropped.** The 30 Dec census of the 50
> documents that fail ONLY 18_displacement ranked 334_patent_document first (n_out 2 against a
> budget of 2, failing only the tail clause, worst_over_tolerance 10.58) and 9 of the 50 carry an
> auto-rule DejaVuSerif paragraph below 9.5 pt. Dropping the floor moved 20 of 244 documents.
> Measured in Google: 19 unchanged in checks, and 334_patent_document 41/42 -> 40/42 - it LOST
> 59_shape_anchor and its n_out went 2 -> 31. worst_dy fell on 9 documents (302 21.0->18.9, 303
> 15.6->13.9, 365 17.4->15.6, 370 10.7->10.1, 381 58.5->57.8, 340 47.0->36.1, 343 15.8->14.7, 350
> 710->637, 394 49.2->44.5) but n_out was unchanged on 17 of the 20, so the arm moves in the right
> direction and not far enough. LibreOffice: 334 40/42 -> 42/42, 340 +23_line_pitch, 343
> +59_shape_anchor, 350 lost 23_line_pitch. Google lost 1 check and gained 0: the floor was not
> what blocked those 9 documents.
>
> **Attempt 74 — the auto-page line over-read charge corrected.** A sub-agent instrumented the
> writer on 334_patent_document and found the page ledger over-reads by ~80 pt: spacingTw charges
> w:line="240" as 240 twips on a page the auto rewrite re-laid with lineRule="auto", where the
> reader lays the face's own box (1.15 * size). For sub-10.4 pt type that is 240 - em*size*20 twips
> a line of phantom page height, 1621 twips on 334, which pushes the model to 17268 tw against a
> 16836 budget, trips the squeeze ladder (f = 0.97146) and lands the last paragraph at 760.35 where
> the page drew 781.89 - Google -25.93 pt on its only failing check. Correcting the charge moved 35
> of 244 documents. Measured in Google: THREE DOCUMENTS BECAME PAGE-COUNT REFUSED
> (300_prescription_rx 45/47 ok -> refused, 332_bom_on_drawing 44/47 ok -> refused,
> 52_one_cm_margin_wide_body 40/42 ok -> refused) - the squeeze the correction removes was the only
> thing keeping those three on one sheet; 334_patent_document 41/42 -> 40/42 (lost 59_shape_anchor)
> and 382_architecture_diagram 40/42 -> 39/42; gains 350_question_paper +23_line_pitch,
> academic-paper-ieee-2col-abstract 39/47 -> 41/47, journal-2col-with-footnotes 38 -> 39,
> table-inside-two-column-page 45 -> 46. LibreOffice gained 18_displacement on 16_right_aligned,
> 22_invoice_four_columns, 394_map_with_legend and 403_crossword_puzzle. Zero documents became
> clean.
>
> What the next run should take from attempt 74: the over-read is real and its size is exact
> (240 - em*size*20 twips a line), but a page the model squeezes to fit is a page the renderer
> really does overflow, so the correction needs a scope that leaves a page that needed the squeeze
> alone - the over-read alone does not name the three documents that refuse (they are ordinary
> auto-rewritten pages with sub-10.4 pt type, the same shape as the 32 that did not).
>
> What the next run should take from attempt 73 and attempt 72: the box-exact arm's face table and
> size floor are both measured and both refuted, and the construct's first-line shift is
> one-directional, so no widening of it is landable without a per-paragraph direction guard.
>
> **After the revert — the margin scope, tested read-only.** `-Dp2w.debugFlow` on the patched build
> gives the corrected page sum as a fraction of the budget: 300_prescription_rx 94.5 % (refused),
> 332_bom_on_drawing 96.6 % (refused), 52_one_cm_margin_wide_body 89.9 % (refused),
> 334_patent_document 94.5 % (gained 18_displacement, lost 59_shape_anchor), 382_architecture_diagram
> 74.4 % (lost 59_shape_anchor). 300 and 334 sit at the same ratio and one refused while the other
> did not, so no margin threshold on the corrected sum separates them.
>
>
> # Why nothing moved this run
>
> Two attempts, both measured end to end in Google and LibreOffice, both reverted. Google clean
> stays 40 of 244; no document became clean.
>
> **Attempt 73 — the box-exact AUTO branch's 9.5 pt floor dropped.** The 30 Dec census of the 50
> documents that fail ONLY 18_displacement ranked 334_patent_document first (n_out 2 against a
> budget of 2, failing only the tail clause, worst_over_tolerance 10.58) and 9 of the 50 carry an
> auto-rule DejaVuSerif paragraph below 9.5 pt. Dropping the floor moved 20 of 244 documents.
> Measured in Google: 19 unchanged in checks, and 334_patent_document 41/42 -> 40/42 - it LOST
> 59_shape_anchor and its n_out went 2 -> 31. worst_dy fell on 9 documents (302 21.0->18.9, 303
> 15.6->13.9, 365 17.4->15.6, 370 10.7->10.1, 381 58.5->57.8, 340 47.0->36.1, 343 15.8->14.7, 350
> 710->637, 394 49.2->44.5) but n_out was unchanged on 17 of the 20, so the arm moves in the right
> direction and not far enough. LibreOffice: 334 40/42 -> 42/42, 340 +23_line_pitch, 343
> +59_shape_anchor, 350 lost 23_line_pitch. Google lost 1 check and gained 0: the floor was not
> what blocked those 9 documents.
>
> **Attempt 74 — the auto-page line over-read charge corrected.** A sub-agent instrumented the
> writer on 334_patent_document and found the page ledger over-reads by ~80 pt: spacingTw charges
> w:line="240" as 240 twips on a page the auto rewrite re-laid with lineRule="auto", where the
> reader lays the face's own box (1.15 * size). For sub-10.4 pt type that is 240 - em*size*20 twips
> a line of phantom page height, 1621 twips on 334, which pushes the model to 17268 tw against a
> 16836 budget, trips the squeeze ladder (f = 0.97146) and lands the last paragraph at 760.35 where
> the page drew 781.89 - Google -25.93 pt on its only failing check. Correcting the charge moved 35
> of 244 documents. Measured in Google: THREE DOCUMENTS BECAME PAGE-COUNT REFUSED
> (300_prescription_rx 45/47 ok -> refused, 332_bom_on_drawing 44/47 ok -> refused,
> 52_one_cm_margin_wide_body 40/42 ok -> refused) - the squeeze the correction removes was the only
> thing keeping those three on one sheet; 334_patent_document 41/42 -> 40/42 (lost 59_shape_anchor)
> and 382_architecture_diagram 40/42 -> 39/42; gains 350_question_paper +23_line_pitch,
> academic-paper-ieee-2col-abstract 39/47 -> 41/47, journal-2col-with-footnotes 38 -> 39,
> table-inside-two-column-page 45 -> 46. LibreOffice gained 18_displacement on 16_right_aligned,
> 22_invoice_four_columns, 394_map_with_legend and 403_crossword_puzzle. Zero documents became
> clean.
>
> What the next run should take from attempt 74: the over-read is real and its size is exact
> (240 - em*size*20 twips a line), but a page the model squeezes to fit is a page the renderer
> really does overflow, so the correction needs a scope that leaves a page that needed the squeeze
> alone - the over-read alone does not name the three documents that refuse (they are ordinary
> auto-rewritten pages with sub-10.4 pt type, the same shape as the 32 that did not).
>
> What the next run should take from attempt 73 and attempt 72: the box-exact arm's face table and
> size floor are both measured and both refuted, and the construct's first-line shift is
> one-directional, so no widening of it is landable without a per-paragraph direction guard.
>
>
> # Why nothing moved this run
>
> One attempt, measured end to end, reverted: attempt 72 widened the box-exact FLOW arm's face
> table from the DejaVu three to the substituted faces the corpus carries (Arial 1.1499, Times New
> Roman 1.1499, Courier New 1.1328, the 03 Dec measured Google line boxes).
>
> The census that motivated it (sub-agent A, 1629 listed out_runs over the 50 documents that fail
> ONLY 18_displacement) found Arial 700 runs, DejaVuSans 502, Times New Roman 340, DejaVuSerif 36,
> Courier New 35, DejaVuSansMono 16, other 0 - so 32 of those 50 carry their out-of-tolerance runs
> on a face the arm's table never returned an em for.
>
> Measured: 16 of 244 word/document.xml moved, all 16 through Google and LibreOffice. 8 gained a
> check, checkbox-blank-05 went 39/42 -> 42/42 CLEAN, and THREE documents got worse:
> 600_reviewed_invoice_with_annotations 39/44 -> 38/44 (+59_shape_anchor),
> 65_two_col_full_width_figure_caption 34/42 -> 33/42 (+23_line_pitch),
> magazine-2col-pullquote-spanning 33/42 -> 32/42 (+47_margins). regress.py --check REFUSED.
>
> Nothing could be narrowed out: the losers span both document scopes the arm has (wide and
> excluded), three face combinations (Arial-only, TNR+Arial, TNR+Courier) and 6.5-20 pt, while the
> winners span the same three axes. So the change is one indivisible thing that costs as much as it
> buys, and the engine is back at 617f6a1e08ffe11c with 0 of 244 documents differing from HEAD.
>
> What the next run should take from it: the face table is a real lever but the construct's
> first-line shift is not one-directional, so the next attempt at this arm needs a per-paragraph
> direction guard (does HEAD put the paragraph's first line BELOW the source position?) rather than
> a wider table.
>
>
>
>
> Accounts share 3% of their significant words - a different account (the cut is 50%).
>
> Accounts share 22% of their significant words - a different account (the cut is 50%).
>
> Accounts share 65% of their significant words - **the same blocker, named twice** (the cut is 50%).
>
> Accounts share 70% of their significant words - **the same blocker, named twice** (the cut is 50%).

## The txt

| | |
|:--|:--|
| Measured | **2026-12-30 18:23** |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **243** (99.6%) |
| Failing at least one check | **1** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 1 documents |

## Subagents

*No subagent was recorded this run.* If one worked, it was not recorded with handoff.py --agent-add, so the next run cannot see it and this row cannot count it.

## Timing

| | |
|:--|:--|
| Slot window | 18:19 → running · 19 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 74 |
| Longest silence | **3.1 min** — from 18:32:43, after `pending.py: reading the pending gate` |
| Silences over 2 min | 1 |
| Time with no tool call | **3 min of 16 = 19%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **16 min** | `######################` |
## Best results this round

| Document | Before | After | Change | Google, every applicable check |
|:--|--:|--:|--:|:--|
| `415_inline_images` | 89.04 | 0.01 | -89.03 | **CLEAN** 42/42 - not a regression |
| `checkbox-acroform-08` | 59.75 | 0.00 | -59.75 | **CLEAN** 42/42 - not a regression |
| `601_fillable_admission_form` | 52.39 | 0.61 | -51.78 | **CLEAN** 42/42 - not a regression |
| `one-page-rotated-180-degrees` | 81.64 | 43.32 | -38.32 | 42/47, failing 18_displacement, 43_within_10pt_x |
| `411_nested_xobject_transforms` | 31.05 | 0.00 | -31.05 | 39/42, failing 04_chars_missing, 17_matched_runs |

## Next run

**Live stage now: C - new document fixing.** Google refused 0, LibreOffice refused 0 of 244, snapshot CLEAR, pending 112 (deferred, not blocking). Read from the store by this report, not from HANDOFF.

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 112 item(s) you can close - run pending.py and take them in its order before the class below. Stage C. 47_margins: three of the four lead-tab guards (!ctx.inColumn, p.align==0, i==0 floor) are now MEASURED to exclude 0 of 244 docxml (FINDINGS/30DEC-47_MARGINS-THREE-OF-THE-FOUR-GUARDS-EXCLUDE-NOTHING-MEASURED-30DEC-fixer.md) - do not re-run them; the only unprobed guard is tickStopTw<0 (needs the tick stop and the lead tab merged into one w:tabs). 18_displacement: the insideH three-term arm (26 solo documents, FINDINGS/30DEC-18_DISPLACEMENT-ONE-CHECK-AWAY-CENSUS-51-DOCS-30DEC-agent.md). Do not retry trHeight tuning, footer parts, or the wrap-charge family.

> **1 item(s) parked** — each carries what was tried and what would re-open it; see the top of `HANDOFF.md`.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*
