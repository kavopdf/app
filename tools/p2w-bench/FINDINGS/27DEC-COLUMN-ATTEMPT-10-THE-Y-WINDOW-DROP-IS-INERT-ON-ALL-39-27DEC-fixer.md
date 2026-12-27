# 27 DEC — `defect-group-big:column` attempt 10/10: the ±10 pt y-window drop is INERT
# on all 39 documents that fail 60 — 0 gained, 0 lost, REVERTED

**Run:** fixer, 27 Dec 18:1x IST slot · **Row:** `defect-group-big:column` (9/10 -> 10/10) ·
**Outcome: REVERTED (no effect)** · engine unchanged `dc5072e4a11656a6` (check-side change) ·
the row reaches its 10-attempt limit with nothing landed.

## The arm (the one on record, untried)

`tools/p2w-bench/verify_google.py`, `_subst_explains` pairing (the line the 27 Dec `coluA-01`
audit named as the last untried arm):

    cand = [sb for sb in smap.get(k, []) if abs(sb[1] - b[1]) <= 10]     # HEAD

replaced by

    cand = smap.get(k) or []                                             # this attempt

so a render line pairs with the nearest source line carrying the SAME exact text key at ANY
baseline distance (`min(cand, key=lambda c: abs(c[1] - b[1]))` below is unchanged). Every other
condition the guard demands is unchanged: `len(gcol) >= 3`, `sub >= 0.8*len(gcol)`, `pairs >= 3`,
the per-face median, the two-pair agreement test, `med < SUBST_RATIO`, `abs(r0-med) <= SUBST_SPREAD`,
the predicted edge.

Attempts 5-7 went around this window (a unique-key bypass for the widest line, the same for every
line, the per-face pair floor 3->2); the window itself had never been relaxed.

## Measured — the whole population the guard can reach

The guard is called only inside the `under` leg of check 60 (`verify_google.py:3330`), i.e. only
for a document whose check 60 has ALREADY failed. The population that can change is therefore the
**39 documents that fail `60_text_column_right_edge` in Google** (the other 205 pass it and the
guard is never entered for them — measured, see the stop-reason census below, 16 of the 39 never
reach it either).

* Built: no engine change, so no rebuild. The tree's `.docx` (engine `dc5072e4a11656a6`) are the
  release `p2w-colsplit-27dec` assets — the same bytes attempt 9 measured.
* All 39 Google + 39 LibreOffice records re-measured on the new check code
  (`gcheck.py --tag p2w-colsplit-27dec --suffix win10a-27dec`, 39 of 39 scored, 0 refused;
  `checks_stamp` moved `sha1:7f52ee3e28ef4e46` -> `sha1:3aba57ef94a8037e`, so the patched check
  code is what ran).
* Compared by check NAME against the committed store, 488 records (244 Google + 244 LibreOffice):

    same failed-set  488 of 488
    gained             0
    lost               0
    newly failing      0

* Google clean **28 of 244**, LibreOffice clean **75 of 244**, refused **0 / 0** — all unchanged.
* `60_text_column_right_edge` failures in Google: **39 -> 39** of 244.

## Why it is inert — the stop-reason census AFTER the drop (P2W_DBG60, the 39 cached Google exports)

The guard is now reached on 23 of the 39 (the other 16 fail 60 on the `over` leg or the `far`
safety net and never enter it). Where it stops, by document:

| stop | n | documents |
|---|---:|---|
| `gcol < 3` | 3 | 041122-Account_Opening_Form, 04_stamp_180deg_upside_down, Account_Opening_Form_Fillable_filled |
| `nohit` — the widest source line's text key occurs nowhere in the render column | 11 | 14_stamp_chars_positioned_td, 311_fir_police_form, 318_court_summons_form, 322_mutual_fund_factsheet, 323_credit_card_statement, Prakashan_Print_Fidelity_Handbook, eq-fraction-03, magazine-2col-pullquote-spanning, one-page-rotated-180-degrees, policy-2col-spanning-section-heading, script-gujarati-04 |
| `pairs < 3` | 5 | 344_customs_declaration (0 of 4), 77_arabic_rtl_document (2 of 3), eq-integral-04 (2 of 6), eq-matrix-05 (0 of 4), eq-mixed-06 (0 of 10) |
| the widest line's face group has 1 pair (`len(grp) < 2`) | 3 | 350_question_paper (Arial-ItalicMT), 405_sheet_music_lyrics (Arial-BoldMT), boq-tender-bill-of-quantities (TimesNewRomanPS-BoldMT) |
| `abs(r0 - med) > SUBST_SPREAD` | 1 | 383_api_docs_page (med 0.976, r0 0.842, spread 0.134, n 21) |
| guard never entered (`over` leg / `far` net) | 16 | 28_value_overflows_cell_txtpos, 332_bom_on_drawing, 38_faux_bold_italic_synthesised, 406_passport_mrz_page, 600_reviewed_invoice_with_annotations, 65_two_col_full_width_figure_caption, 66_two_col_footnotes_bottom, 69_two_col_legal_numbered_clauses, academic-paper-ieee-2col-abstract, eq-inline-01, gst-invoice-horizontal-rules-only, legal-lineno-table-04, question-paper-marks-right-margin, script-malayalam-06, script-tamil-01, text-held-twice-shadow-text |

The same census run against HEAD's check code (pre-patch, same 39 exports) gives the same stop
reason for every document except where the drop let the guard walk further into a later page
(041122: HEAD stops `nohit` after two ArialMT face groups of n=30 and n=10; after the drop it
reaches `gcol=2` on a later page) — the extra pairs never survive to a True.

So the window was NOT the binding constraint on any of the 39: after dropping it, every one of
them still stops at a legitimate refusal — a column with fewer than three lines, a widest line
whose text does not occur in the render at all, fewer than three exact-text pairs, a face group
of one, or a ratio spread of 0.134 against `SUBST_SPREAD` 0.10.

## Reverted, and why

Zero documents gained a check and zero lost one. Landing it would cost a full 244-document
Google re-measure to move the check-code stamp and would change no verdict, so the patch and the
39 re-measured records were restored to HEAD (`git checkout -- tools/p2w-bench/verify_google.py
benchmarks/gverify benchmarks/gverify-lo`), `checks_stamp` back to `sha1:7f52ee3e28ef4e46`,
`gverify.py --report` google 28 / libreoffice 75 / refused 0-0, `regress.py --check` PASS.

## Row state

`defect-group-big:column` is at **10 of 10** — the kind's limit — with no landing. The row closes
by its attempt limit (SKIPPED: reached 10 attempts without closing), the same way
`defect-group-big:chars-missing`, `:table`, `:page-count` and the rest closed. The frozen snapshot
then holds **2 open rows**: `defect-group-big:field` (3/10) and `defect-group-big:font` (5/10).

## The instrument this run left behind

`/scratch/work/gcache.py` (this run) caches a document's Google export PDF under
`/scratch/work/gexp/<stem>.pdf` (upload -> convert -> export -> local copy, same path gcheck
uses). A check-side arm can then be scored offline with `verify_google.py <src> <export>
--docx <docx>` in about a second per document instead of a 4-minute Drive round trip — this run
re-scored all 39 exports twice (HEAD code and patched code) to build the census above.
`gcheck.py` re-uploads for every arm; the export is a property of the bytes, not of the arm.
