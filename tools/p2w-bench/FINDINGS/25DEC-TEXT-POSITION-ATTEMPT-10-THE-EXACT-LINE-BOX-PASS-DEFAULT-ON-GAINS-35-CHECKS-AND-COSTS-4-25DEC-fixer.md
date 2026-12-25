# 25 DEC (fourth run) — `defect-group-big:text-position` attempt 10 of 10: the exact-line-box pass as a
# default gains 35 checks on the corpus and costs 4 documents one check each — reverted, row at its limit

Fixer slot 13:19 IST (25 Dec). Stage B. Frozen row `defect-group-big:text-position`, **attempt 10 of 10**.
Outcome: **reverted**. Row reached its limit (10/10) and is now SKIPPED; snapshot open 15 -> 14.

## The lead this attempt took

`FINDINGS/22DEC-LINEBOX-TIER2-WAS-DEAD-CODE-...` censused the population the pass can move at **19
documents** (the solo-18 documents that carry an exact line box below Google's floor) and measured only
7 of them (415_inline_images cleared; the six heaviest: no gain, no loss). **The remaining 13 were never
measured in Google** — the finding says so in its own "What this run did not do".

## Step 1 — the 13, measured (Google, primary)

The pass applied to the 13 with `linebox.transform(..., pages=1, tier2=False)`, the arm built in
`/scratch/work/arm10/out`, published as release `p2w-linebox13-25dec`:

    gcheck.py --tag p2w-linebox13-25dec --suffix lb13-25dec --stems-from lb13.txt --jobs 4 --build-from /scratch/work/arm10/out
    measured 13 of 13 (0 not measured, 0 refused-or-failed)

All 13 store records matched the tree's `word/document.xml` before the measurement, so the "before" is
the committed verdict for the same bytes.

| document | HEAD Google | arm |
|---|---|---|
| `41_coloured_headings_white_bg` | 41/42 `18_displacement` | **42/42 CLEAN** |
| the other 12 | 41/42 - 46/47 | identical |

LibreOffice: unchanged on all 13 (13 of 13 same pass count). So the reachable class is now measured
whole: 19 documents, **2 cleared** (415_inline_images, 41_coloured_headings_white_bg), 0 lost, 0 refused.

## Step 2 — the pass as a DEFAULT, whole corpus

Change: `tools/p2w-bench/linebox.py` `enabled()` default `P2W_LINEBOX` "0" -> "1" (tier 2 stays off;
it is refuted at corpus scale, 29 of 244 LO documents lose a check). Built: `corpus-convert.py --force
-j 8`, 244/244 in 1.9 min, engine `f909929be1cbc03c`. **99 of 244 `word/document.xml` moved** (the 13
already measured reproduce byte-identically).

Measured in Google on all 99: release `p2w-linebox-all-25dec`,
`gcheck.py --suffix lbland-25dec --stems-from lbchunk_0{0,1,2} --jobs 4` (33 + 33 + 33) plus
`Account_Opening_Form_Fillable_filled` re-measured alone: **99 of 99, 0 refused-or-failed**.

| whole corpus, Google | HEAD | pass on |
|---|---:|---:|
| clean (every check passed) | 28 | **29** |
| documents that gained a check | — | **35** |
| documents that lost a check | — | **4** |
| page-count refusals | 0 | 0 |

The 4 losses, each on a DIFFERENT check:

    76_devanagari_table               44 -> 43   47_margins newly failing
    balance-sheet-and-profit-loss     45 -> 44   23_line_pitch
    checkbox-acroform-08              39 -> 38   59_shape_anchor
    script-telugu-03                  36 -> 35   34a_span_size_match

LibreOffice, whole corpus: 4 documents gain a check, **3 lose one** —
`23_timetable_grid_txtpos` 47->45, `311_fir_police_form` 47->46, `legal-lineno-table-04` 44->43.

## Why it did not land

NO DOCUMENT GETS WORSE. +35 checks and +1 clean document against 4 Google documents and 3 LibreOffice
documents one check down is not a trade this pipeline makes, and the losses are on four different
checks so no single scope predicate removes them. Two of the four losses are Indic faces
(76_devanagari_table, script-telugu-03 — faces whose measured Google box is 1.30-1.56 em, not the
1.15 em the pass assumes) but the other two are Latin, so a face scope alone does not close it.

Reverted: `linebox.py` restored, corpus rebuilt at HEAD `f909929be1cbc03c` (244/244),
`benchmarks/gverify` and `benchmarks/gverify-lo` restored to HEAD. `gverify.py --report`: **244
verified | 28 pass every check offered | 0 refused**, google 244 of 244 current, libreoffice 244 of
244 current. `regress.py --check` PASS.

## What this leaves for the next cycle

* The pass is worth **35 checks for 4**; the row is at its limit and is SKIPPED, so this is a note, not
  a work order until the last stage of the last cycle revisits skipped rows.
* The 19-document reachable class is now measured whole in Google: 2 clear.
* `18_displacement` still fails 208 of 244 and is still the only failing check on 43 of them.
