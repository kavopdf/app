# 25 DEC (second run) — `defect-group-big:gate` attempt 9 of 10: the tight guard re-measured on the PRODUCT path clears 8 of 44, loses 5 and adds one Google page-count refusal

Fixer slot 07:09 IST (25 Dec). Stage B. Frozen row `defect-group-big:gate`, **attempt 9 of 10**.
Outcome: **reverted** — not landable.

## Why this attempt exists at all

The 00:4x run's attempt 8 (`25DEC-GATE-ATTEMPT-8-…`) built both halves of its paired measurement
with `variant-convert.py`. That tool ran only `_merge_carriers`, not the five post-passes
`corpus-convert.py:1081-1085` runs, and linked no `.ocr.json` sidecar — so **17 of the 44** were a
different document than the product. Fixed this run (commit `b33408d76`): a fresh
`variant-convert.py` build now matches the corpus build on **244 of 244** `word/document.xml`.

With the path fixed the arm had to be measured again, because the attempt-8 loss list was 5 of 6 on
documents that were not the product.

## The arm (unchanged in substance)

`DocxWriter.spacing()`, auto branch, at the floor: where `b < 0` would write a line box smaller than
the pitch the page drew, `-Dp2w.autoTight=skip` returns the exact spacing instead. Arm props:
`-Dp2w.lineRule=autoflow -Dp2w.autoTight=skip`. Engine built (7 s), 244 of 244 converted through the
fixed `variant-convert.py`.

## Measured in Google, all 44 (primary)

    gcheck.py --tag p2w-tightfix44-25dec --suffix tightfix44a-25dec --stems-from exact44a.txt --jobs 2
    gcheck.py --tag p2w-tightfix44-25dec --suffix tightfix44b-25dec --stems-from exact44b.txt --jobs 2
    measured 43 of 44 - eq-matrix-05 refused (2 pages, want 1)

The before is the store record for 42 of the 44 (their `docxml` is the product's); for
`gst-invoice-horizontal-rules-only` and `script-gujarati-04` the store's docxml is not the product's,
so both were re-measured at HEAD product this run (release `p2w-head2-25dec`): 32/42 and 37/47.

| on the 44, Google | HEAD product | arm |
|---|---:|---:|
| clean (every check offered passed) | **0** | **8** |
| documents that gained a check | — | 21 |
| documents that lost a check | — | **5** |
| page-count refusals | 0 | **1** |

Became clean: `20_numbered_list_separate_column_txtpos`, `410_form_xobject_reused`,
`413_tagged_pdf_actualtext`, `414_transparency_softmask`, `415_inline_images`,
`601_fillable_admission_form`, `checkbox-acroform-08`, `checkbox-blank-05`.

The 5 losses:

    600_reviewed_invoice_with_annotations   39 -> 38 / 44
    65_two_col_full_width_figure_caption    34 -> 33 / 42
    76_devanagari_table                     44 -> 43 / 47
    magazine-2col-pullquote-spanning        33 -> 32 / 42
    script-telugu-03                        36 -> 35 / 42

And `eq-matrix-05` **becomes a Google page-count refusal, 1 -> 2 pages** (HEAD product measured at
1 page today: `gpage.py --tag p2w-eqfix-25dec --suffix eqfix25dec --stems eq-matrix-05` -> 1).

## What attempt 9 proves that attempt 8 did not

* The fixed build path removes one of the two losses attempt 8 attributed to the guard:
  `script-gujarati-04` is 37 at HEAD and 37 on the arm (no loss), `legal-lineno-table-04` 39 -> 39.
* The guard still costs 5 documents a check and now **adds a refusal**, so it cannot land in this
  form. `eq-matrix-05` is the disqualifying one: a refusal is never traded for a check.
* The 8 cleans are real and reproduce attempt 8's list exactly on the correct bytes.

## State at the end

Engine reverted to HEAD (`f909929be1cbc03c`), rebuilt, corpus at HEAD, `benchmarks/gverify*`
restored to HEAD (the arm's verdicts removed), `regress.py --check` PASS.
Row `defect-group-big:gate` now **9 of 10**; one attempt left.
