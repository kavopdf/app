# 25 DEC — `defect-group-big:gate` attempt 8 of 10: the tight guard cuts the autoflow losses 12 -> 6, and a fresh HEAD measurement disagrees with the store on 11 of the 44

Fixer slot 05:55 IST (25 Dec). Stage B. Frozen row `defect-group-big:gate`, **attempt 8 of 10**.
Outcome: **reverted** (6 documents still lose a check). Tree at HEAD, store restored.

## What the morning's arm left

`25DEC-AUTOFLOW-ON-THE-44-CLEARS-8-IN-GOOGLE-AND-LOSES-12-25DEC-fixer.md` (attempt 7) measured
`-Dp2w.lineRule=autoflow` on the 44 documents whose first paragraph is a hairline `exact` flow line
with `w:pgMar w:top > 0`: Google clean 0 -> 8, 24 documents gained a check, **12 lost one**.

## The change (attempt 8)

`DocxWriter.spacing()`'s auto branch has one place that writes a line box SMALLER than the pitch the
page drew: the floor, `if (b < 0) { lineOut = beforeTw + lineTw; b = 0; }`. With `lineRule="auto"`
Google reads `w:line` in 240ths of a line height, so a hairline's worth of twips (13) is a 0.05-line
box - consecutive lines overlap. 7 of the 12 losses in the morning's arm were `23_line_pitch`.

The arm: `-Dp2w.autoTight=skip` refuses the auto construct exactly there and writes the exact
spacing instead (`exactSpacing()`, the old `!auto` branch extracted to a method so both paths call
it). The guard fired on **11 of the 12 documents that lost a check**.

    P2W_PROPS="-Dp2w.lineRule=autoflow -Dp2w.autoTight=skip"
    variant-convert.py /scratch/work/variant/tight   ->  244 of 244 converted
    gcheck.py --tag p2w-tight44-25dec --suffix tight44-25dec --stems-from /tmp/exact44.txt \
              --jobs 4 --build-from /scratch/work/variant/tight   -> measured 43 of 44
              (eq-matrix-05 refused: 2 pages, want 1 - see below)

## The measurement is PAIRED, and that matters

The store's verdict for 17 of the 44 carries a `docxml` this HEAD build does not emit, so a
before taken from the store is not a before on these bytes. Both halves were measured today on this
pod:

    gcheck.py --tag p2w-head44-25dec --suffix head44-25dec ... --build-from /scratch/work/variant/head

| on the 44, Google (primary) | HEAD build, measured today | tight-guard arm |
|---|---:|---:|
| clean (every check offered passed) | **0** | **8** |
| documents that gained a check | — | **20** |
| documents that lost a check | — | **6** |

Became clean: `20_numbered_list_separate_column_txtpos`, `410_form_xobject_reused`,
`413_tagged_pdf_actualtext`, `414_transparency_softmask`, `415_inline_images`,
`601_fillable_admission_form`, `checkbox-acroform-08`, `checkbox-blank-05`.

The 6 that still lose (the reason it does not land):

    600_reviewed_invoice_with_annotations   59_shape_anchor
    76_devanagari_table                     47_margins
    legal-lineno-table-04                   59_shape_anchor
    magazine-2col-pullquote-spanning        43_within_10pt_x, 47_margins
    script-gujarati-04                      25_invisible_text
    script-telugu-03                        34a_span_size_match

`23_line_pitch` - 7 of the 12 losses this morning - is gone from the loss list. What remains is not
a pitch loss: it is content moved by the auto box where the substitute face's line height is wider
than the engine's `AUTO_LINE_EM` 1.15.

## Second variant, refuted: `-Dp2w.autoEm=1.38` + the guard

Same 44, same method: clean **0**, 14 gained, **7 lost**. Refuted. (Raising the box makes
`before = pitch - 1.38 em` negative on more paragraphs, so the guard skips more of the documents
that gained and the losses move rather than vanish.)

## The finding that outranks the arm: the store does not describe the HEAD build on 11 of the 44

The fresh HEAD measurement (43 documents, same pod, same build) differs from the committed store on
**11 of the 44**: 10 are better on HEAD than the store says and 2 are worse. Among them:

    eq-matrix-05   store 31/42, 1 page, docxml 043dbb48 (23 Dec)  ->  HEAD 2 pages, want 1, REFUSED
    65_two_col_footnotes_bottom   store 35/42  ->  HEAD 33/42 (23_line_pitch)
    322_mutual_fund_factsheet     35 -> 37        600_reviewed_invoice...   39 -> 41
    gst-invoice-horizontal-rules-only 32 -> 35   script-gujarati-04 37 -> 38
    legal-lineno-table-04 39 -> 40   magazine-2col... 33 -> 34   policy-2col... 32 -> 33
    69_two_col_legal_numbered_clauses 31 -> 32

**`eq-matrix-05` is a GOOGLE PAGE-COUNT REFUSAL on the product the tree emits today.** The folded
product (raw `2e916a5aab82d94d`, `_merge_carriers` -> `ee5b0b0044ac2e1e`) renders at 2 pages against
a 1-page source, measured twice (00:54 and 00:58 UTC) through two different releases. The store
holds a 23 Dec verdict on a *different* document.xml (`043dbb48...`, 1 page, 31/42), so
`gverify.py --report` printed `0 refused` while the build it claims to describe is refused.
If that reading holds, **Stage A is open again with Google refused = 1**, and `page-count:eq-matrix-05`
is the row.

Not proved here: whether the 23 Dec record was an arm record (the leak the 24 Dec finding described)
or a build that no longer reproduces. The build itself is deterministic - `ConvertOne`,
`ConvertAll` single, `ConvertAll` on the 8-shard set and the carrier fold all reproduce
`2e916a5a -> ee5b0b00` on this pod.

## Files

- `app/src/main/java/com/kavopdf/app/engine/DocxWriter.java` - reverted to HEAD (`exactSpacing()` and
  the `p2w.autoTight` guard are NOT in the tree).
- `benchmarks/gverify/`, `benchmarks/gverify-lo/` - restored to HEAD; the arm records were removed by
  `git checkout` (the arm's numbers are in this file).
- releases left in place: `p2w-tight44-25dec`, `p2w-head44-25dec`, `p2w-tight138-44-25dec` (44
  assets each; nothing deleted).
