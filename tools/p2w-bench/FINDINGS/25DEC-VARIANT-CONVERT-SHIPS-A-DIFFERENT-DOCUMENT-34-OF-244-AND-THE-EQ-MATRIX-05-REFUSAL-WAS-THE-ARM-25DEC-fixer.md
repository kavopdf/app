# 25 DEC — `variant-convert.py` built a document the pipeline does not ship on 34 of 244, and the `eq-matrix-05` "Google refusal at HEAD" was that arm

Fixer slot 07:09 IST (25 Dec). Stage D (pipeline tool), legal alongside Stage B.

## The claim that had to be checked first

The 00:4x run's finding
(`25DEC-GATE-ATTEMPT-8-THE-TIGHT-GUARD-CUTS-THE-AUTOFLOW-LOSSES-12-TO-6-AND-THE-STORE-DISAGREES-WITH-HEAD-ON-11-OF-44-25DEC-fixer.md`)
said **eq-matrix-05 renders 2 pages in Google where the source has 1 — a Google page-count refusal on
the product the tree emits today**, and that Stage A was therefore open with Google refused = 1.

It is not. The document it measured was built by `variant-convert.py`, and that tool does not run the
post-pass chain the product runs.

## The measurement

    corpus build  /scratch/work/p2w/out/eq-matrix-05.docx   document.xml  043dbb48…  (109681 b)
    arm build     p2w-head44-25dec asset eq-matrix-05.docx  document.xml  ee5b0b00…  (113939 b)
    store record  benchmarks/gverify/eq-matrix-05.json      docxml        043dbb48…  pages 1, 31/42 (23 Dec)

    _merge_baselines(arm build)  -> 2 merges  ->  043dbb48…   BYTE IDENTICAL to the product

So the 23 Dec store verdict (1 page) describes the product's bytes; the 2-page render belongs to the
arm's bytes. `gverify.py --report` printing **0 refused of 241** was right, and the previous run's
"Stage A is open" is refuted.

## The defect, measured on all 244

`corpus-convert.py` runs FIVE post-passes on every document it converts
(`corpus-convert.py:1081-1085`): `_merge_carriers`, `_merge_baselines`, `_page_fit`, `_rowgap`,
`_linebox`. It also symlinks the `<stem>.ocr.json` sidecar into the shard for the image-only scans
(`:1049-1064`). `variant-convert.py` ran `_merge_carriers` ONLY and linked no sidecar.

Measured this run, same engine in the tree (f909929be1cbc03c), same source PDFs:

    variant-convert at HEAD        vs corpus build   ->  34 of 244 differ
    + _merge_baselines                                ->  11 of 244 differ   (358 merges)
    + _page_fit / _rowgap / _linebox                  ->   8 of 244 differ   (the 8 image-only scans)
    + the .ocr.json sidecar                           ->   0 of 244 differ

That is the whole of it: every arm built through `variant-convert.py` was the product on 210 of 244
documents and a DIFFERENT document on 34 — including eq-matrix-05, script-telugu-03,
script-gujarati-04, legal-lineno-table-04, magazine-2col-pullquote-spanning and
600_reviewed_invoice_with_annotations, which are exactly the documents the 25 Dec attempt-8 loss
list and the "11 of the 44 disagree with the store" list name.

## The change

`tools/p2w-bench/variant-convert.py`:

* runs the same five post-passes as `corpus-convert.py`, in the same order, before the arm is measured
  (`_rowgap` / `_linebox` stay dormant unless `P2W_ROWGAP` / `P2W_LINEBOX` are set — the same
  switches the corpus build obeys);
* calls `corpus-convert.ensure_sidecar()` for the PDFs it converts and symlinks the `.ocr.json` into
  each shard, as `corpus-convert.py:1049-1064` does.

Verified after the change: a fresh `variant-convert.py /scratch/work/variant/fixed2` on all 244
PDFs yields **0 of 244** documents whose `word/document.xml` differs from `/scratch/work/p2w/out`.
`regress.py --check` PASS (no engine change, corpus unchanged).

## What this costs and what it buys

An arm measured through this path before today was measured on a different document on 34 of 244,
and every "the store disagrees with HEAD" line in the last two reports has to be re-read as "the arm
disagreed with the product" until it is re-measured through the fixed tool.

`postpass.py` is the second path with the same hole: it runs carriers, baselines and page_fit but
not rowgap or linebox. Left alone this run (it is dormant-gated and does not feed the gate); it is
named here so the next run fixes it rather than rediscovering it.
