# THE CORPUS IS NOT THE ENGINE'S OUTPUT: 1,381 CARRIER PARAGRAPHS ARE FOLDED IN THE BENCHMARK AND SHIPPED UNFOLDED BY THE APP

**16 Dec 2026, relay slot. Measured, not read.**

## What is measured, and what is shipped

`corpus-convert.py` calls `_merge_carriers()` on every converted file
(`merge-anchor-carriers.py`): consecutive `anchorShape()` carrier paragraphs - a `<w:p>` whose only
content is `<w:r><w:drawing>` with `wp:positionH/V relativeFrom="page"` - are folded into one. The
engine does **not** do this. `DocxWriter.anchorShape()` writes one paragraph per anchored shape; the
`shape()` path folds per page into `ctx.shapeCarrier` and `flushShapes()` writes one paragraph, but
the `anchorShape()` path was never given the same treatment.

Measured this run, same PDF, same engine (`19282927258e6ed6`), two paths:

    java ConvertAll  eq-matrix-05.pdf                    -> 35 anchor-only carrier paragraphs
    p2w/out/eq-matrix-05.docx  (corpus-convert, merged)  ->  3

Corpus-wide, the merge folded **1,381** carrier paragraphs in this run's conversion (`variant-convert`
prints the number; `corpus-convert` does the same work).

## Why it matters

1. **The benchmark scores a file the app does not produce.** Every Google page count in
   `benchmarks/gverify/` is measured on the merged file. The phone writes the unmerged one, which
   carries one extra line box per anchored shape - the exact construct the merge exists to remove.
   For `eq-matrix-05` the difference is 32 line boxes on a one-sheet source.
2. **It hides the defect from the table.** `eq-matrix-05` measures 2 pages in Google on the merged
   file (measured this run, `gpage-local.py`, last-page ink 205.5 pt). The unmerged file measured
   621.3 pt of ink on page 2 in the same session - three times the overflow, and both are refused, so
   the table cannot tell the two apart.
3. **It is a pipeline-state trap.** The merge only runs when a document is converted. A document
   converted before the merge was fixed keeps its carriers until the engine moves, because the
   conversion cache is keyed on the engine and the PDF, not on the post-processor. That is why
   `eq-matrix-05` still carried 37 carriers in `p2w/out` at the start of this run while
   `merge-anchor-carriers.py --dry-run` said it would fold 32 of them.

## What the next run should do

The fix belongs in the engine, not in a post-processor: fold consecutive `anchorShape()` carriers
into one paragraph at the point of emission, so the app ships what the benchmark measures. The
post-processor then folds zero and stays as the check that it does. That is an engine change and it
needs the full corpus pass, which this run did not have left; the construct itself is already proven
(the corpus has carried it for weeks), and the measurement it needs is a conversion, not a new arm.

Until then, **no number in `benchmarks/gverify/` describes the .docx the user opens** for any
document with anchored shapes. That is the sentence to carry forward.
