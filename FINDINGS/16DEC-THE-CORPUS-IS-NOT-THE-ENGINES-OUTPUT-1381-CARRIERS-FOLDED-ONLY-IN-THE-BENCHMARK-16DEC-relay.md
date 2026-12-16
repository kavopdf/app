# THE CORPUS IS NOT THE ENGINE'S OUTPUT — MEASURED, AND MOSTLY ALREADY KNOWN

**16 Dec 2026, relay slot. Corrected after an adversarial audit in the same run
(`16DEC-THREE-FINDINGS-ADVERSARIAL-REVIEW.md`).**

## What is measured, and what is shipped

`corpus-convert.py` folds consecutive `anchorShape()` carrier paragraphs — a `<w:p>` whose only
content is `<w:r><w:drawing>` with `wp:positionH/V relativeFrom="page"` — into one, by importing
`merge-anchor-carriers.py` as a module (`corpus-convert.py:467`, called from `convert_shard()` at
`:457` and `:756`). The **body** path of `anchorShape()` writes one paragraph per anchored shape and
is not folded by the engine.

CORRECTED: the first version of this file said the `anchorShape()` path was never given the same
treatment. It was, for one branch — `DocxWriter.java:8235` writes into `ctx.shapeCarrier` when
`ctx.inColumn`, and `flushShapes()` emits the page's shapes as one paragraph. Only the body path
still emits one `<w:p>` per shape.

Measured this run, same PDF, same engine (`19282927258e6ed6`), two paths:

    java ConvertAll  eq-matrix-05.pdf                    -> 35 anchor-only carrier paragraphs
    p2w/out/eq-matrix-05.docx  (corpus-convert, merged)  ->  3

Corpus-wide this run's conversion folded **1,381** carrier paragraphs (`variant-convert` prints the
number; `corpus-convert` does the same work).

## Why it matters — and how much

1. **The benchmark can score a file the app does not produce.** The merge only runs on a conversion,
   and the conversion cache is keyed on the engine and the PDF, not on the post-processor, so a
   document converted before the merge was fixed keeps its carriers until the engine moves. That is
   why `eq-matrix-05` carried 37 carriers in `p2w/out` at the start of this run while
   `merge-anchor-carriers.py --dry-run` said it would fold 32 of them.
   CORRECTED: the first version said *every* Google page count in `benchmarks/gverify/` is measured on
   the merged file. That is true only since the 15-16 Dec re-measure;
   `PAGE-COUNT-REFUSED-VERDICTS-PREDATE-THE-MERGE-03DEC-fixer.md` measured the opposite for the eight
   refusals before it.
2. **The charge per carrier is not 0.83 pt on this document.** CORRECTED: `merge-anchor-carriers.py`'s
   docstring prices a carrier at "about 0.83 pt" (measured on `60_page_border`); on `eq-matrix-05`
   `THE-SIX-SINGLE-SHEET-OVERFLOWS-...-16DEC-relay.md` §2.3 measures **13.3–23.0 pt each**. At 0.83 pt
   the whole effect on this document is 27 pt and the fold would be pointless; at 13.3 pt it is about
   426 pt, which is what the render shows.
3. **What the fold is worth, measured this run.** Same session, `gpage-local.py`: the unmerged file
   puts its last-page ink at y = 621.3 pt and the merged file at y = 205.5 pt, both on 2 pages against
   a 1-sheet source. CORRECTED: those are ink-bottom y coordinates, not amounts of ink — "three times
   as far down the sheet", not "three times the overflow".
4. **The fold closes nothing.** It was measured at corpus scale on 08 Dec: 217 of 219 documents
   unchanged, debt 63 -> 63, LibreOffice 219/219 held, **and the page still broke**
   (`CARRIER-FOLD-LANDED-...-08DEC-agent.md:14-43`). It is a product-fidelity fix, not a page-count fix.

## This was already known — the honest attribution

CORRECTED: the first version presented all of this as discovered. It is in the repository:

* `THE-SIX-SINGLE-SHEET-OVERFLOWS-ARE-SIX-MECHANISMS-...-16DEC-relay.md` §2.3 — 35 carriers, 23.0 and
  13.3 pt each, the 10,621-twip deficit;
* `UNTRIED-ARMS-VS-THE-NINE-REFUSALS-16DEC-agent.md` arm A1 — "write the 35 body paragraphs ... as one
  paragraph (or into `ctx.shapeCarrier`)", with its refutation test;
* `PAGE-COUNT-REFUSED-VERDICTS-PREDATE-THE-MERGE-03DEC-fixer.md` — the benchmark-vs-app gap and the
  merge's wiring history, including a corpus run that folded nothing because the helper was called
  from a path nobody runs;
* `CARRIER-FOLD-LANDED-...-08DEC-agent.md` — the corpus-scale measurement above.

What is new in this run is the count (**1,381** folded in one conversion) and the reminder that the
cache key does not include the post-processor.

## What the next run should do

Nothing in the engine for this, unless the product-fidelity gap is judged worth an engine change: fold
the body path's `anchorShape()` carriers into `ctx.shapeCarrier` like the `inColumn` branch already
does. That is a writer change and it needs the full corpus pass; the construct is proven and the
measurement it needs is a conversion, not a new arm. It will not clear a refusal.
