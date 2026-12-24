# 25 DEC — the flow-only auto box on the 44 hairline-exact documents: Google clean 0 -> 8, 24
# documents improved, and 12 lost a check. Measured on all 44 in Google, not landed.

Fixer slot 03:19 IST, Stage B, frozen row `defect-group-big:gate`, **attempt 7 of 10** (attempt 6,
the first-line ink ascent, is in the same file's second half).

## The arm

No source edit: the engine already has the construct as properties.

    P2W_PROPS="-Dp2w.lineRule=autoflow" python3 tools/p2w-bench/variant-convert.py /scratch/work/variant/autoflow

`lineMode()` maps `autoflow` -> LINE_MODE 1 = flow lines only (`autoFlowLines()` true,
`autoCellBoxes()` false). NOTE the class docstring at DocxWriter.java:311 says the opposite
("auto (flow AND cells), autoflow (flow only)") — the code is right and the docstring is inverted.
AUTO_LINE_EM is the default 1.15, no autoBox, no autoFirst, no autoScope.

    181 of 244 word/document.xml moved (compared with a snapshot of the HEAD build's docxml taken
    before the conversion).  244 converted in 1 min 1 s (8 workers).

The 44 measured are the documents whose first paragraph is a hairline-exact flow line with
`w:pgMar w:top > 0` (the set 24DEC-AGENT-TOPMARGIN-415.md named: 44 of 44 fail 18_displacement):

    release  p2w-autoflow44-25dec   (44 .docx from /scratch/work/variant/autoflow)
    python3 tools/p2w-bench/gcheck.py --tag p2w-autoflow44-25dec --suffix autoflow44-25dec \
        --stems-from /scratch/work/exact44.txt --jobs 4 --build-from /scratch/work/variant/autoflow
    -> measured 44 of 44 (0 not measured, 0 refused-or-failed)

## Google (primary), before = the committed HEAD verdict, after = this arm

| | before | after |
|---|---:|---:|
| clean (every check offered passed) | **0** | **8** |
| documents that gained a check | — | **24** |
| documents that lost a check | — | **12** |
| failing check-instances over the 44 | 248 | **206** |
| page-count refusals | 0 | 0 |

Became clean: `20_numbered_list_separate_column_txtpos`, `304_package_insert_small_print`,
`306_clinical_protocol_synopsis`, `323_credit_card_statement`, `372_timesheet_grid`,
`392_statistical_console_output`, `407_id_card_front_back`, `415_inline_images`.
`18_displacement` cleared on 413, 414, 415, 410, 411, 65, 66, 601, 20_numbered and others —
this is the construct the 24 Dec probe asked for.

**The 12 that lost a check (the reason it does not land):**

   600_reviewed_invoice_with_annotations  59_shape_anchor
   66_two_col_footnotes_bottom            23_line_pitch
   69_two_col_legal_numbered_clauses      26_text_overlap
   76_devanagari_table                    47_margins
   eq-inline-01                           26_text_overlap
   eq-matrix-05                           26_text_overlap
   gst-invoice-horizontal-rules-only      26_text_overlap
   legal-lineno-table-04                  59_shape_anchor
   magazine-2col-pullquote-spanning       47_margins
   script-gujarati-04                     25_invisible_text
   script-mixed-indian-07                 44_header_footer
   script-telugu-03                       34a_span_size_match

## LibreOffice (secondary), the same 44

clean 18 -> 17; one document lost 5 checks (`gst-invoice-horizontal-rules-only`: 17_matched_runs,
18_displacement, 43_within_10pt_x, 47_margins, 60_text_column_right_edge). 0 gained.

## Why it does not land

OWNERSHIP 4d (the user, 19 Dec): no regression of any type is accepted, and 12 documents are worse
in Google. `regress.py --check` would refuse. The arm is a property, so the revert is the store:
the 44 arm verdicts were restored by `git checkout -- benchmarks/gverify benchmarks/gverify-lo`,
and the store is back to HEAD truth (truthnow 28 of 244, engine f909929be1cbc03c).

What the next run has: a construct that **clears 18_displacement on the 44 and costs 12 other
checks** — the loss is concentrated in `26_text_overlap` (3), `59_shape_anchor` (2), `47_margins`
(2), `23_line_pitch`, `25_invisible_text`, `44_header_footer`, `34a_span_size_match`. A narrower
scope (e.g. only where the first paragraph is hairline-exact, which is the 44 measured here and not
the 181 the flag moved) was NOT measured; that is the next arm.

## The measurement leak this run found and repaired

The arm conversion rewrote 4 `benchmarks/gverify/*.json` records at 22:01 UTC with the ARM build's
`docxml` stamped `engine f909929be1cbc03c` (the tree engine): `305_vaccination_certificate`
(page_count_refused, failed []), `script-gujarati-04`, `gst-invoice-horizontal-rules-only`,
`one-page-rotated-180-degrees`. `truthnow.py` then read **29 clean** where the truth was 28, and
the truth-watch cron committed that state (`f835494e2`, 22:16 UTC). The three that differed from
the HEAD build were re-measured on HEAD bytes (`gone.py --tag p2w-head-restore-25dec --suffix
headrestore25dec`): 305 39/47, script-gujarati-04 37/47, gst-invoice 32/42. truthnow back to 28.
**Who wrote them was not found** — `corpus-convert.py` has no call to `gverify.collect`, and
nothing in the tree calls it but `gcheck.py` / `gone.py`. That is the open question.

## Second half of the run — attempt 6, the first-line ink ascent (refuted)

`firstLineTopGap(baselineY, size, linePt) = baselineY - ASCENT*size` at the five first-line sites
(6195/6246/6803/7215/7292). Built 7 s, 234 of 244 docxml moved (415 `w:top` 5230 -> 5038 tw).
Google (gone.py, release p2w-topgap-ascent-25dec): 415 41/42 -> 41/42, med_dy 15.8 -> 6.2,
worst 21.82 -> 12.22 — the first line goes into tolerance, the second stays out because the
hairline exact box is still charged 1.149 em. LibreOffice 415 42/42 -> 41/42. Reverted.
