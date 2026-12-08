# The carrier fold is safe and lands, but it does not close the page

08 Dec 2026 · agent · corpus measured, then one Drive round-trip

## What landed

Commit `483a68b45` (pushed as `a41da5c8f`): `anchorShape()` now folds its box into
`Ctx.shapeCarrier` the way `shape()` and `shapeRun()` already did, instead of writing one
`<w:p>` per anchored box. 407 carrier paragraphs folded on the 34 documents that ship in the
repo — Prakashan 383 → 47, eq-matrix-05 35 → 3, legal-lineno-table-04 25 → 2.

## Corpus measurement — the first engine change today that costs nothing

239 of 243 documents scored on the patched engine `2f7bfc8e`:

| | |
|---|---|
| compared | 219 |
| better | 1 (0.08) |
| worse | 1 (0.04) |
| unchanged | **217** |
| debt vs the 15 Nov baseline | **63 → 63, unchanged** |
| LibreOffice page counts | **219 of 219 held** |

Every other engine attempt today moved pixels on dozens of documents. This one does not,
because it writes the same visible text and the same shape geometry and only changes which
paragraph holds the anchors — LibreOffice lays the same bytes. The previous attempts rewrote
`w:before`, `w:line` and the cell box, which is exactly the pitch LibreOffice lays.

## But it does not fix the page count

`05_round_company_seal_curved_text`, real Drive round-trip on the patched build:

| | |
|---|---|
| source | 1 page |
| Google, carrier fold | **2 pages** |
| page 2 | 83 characters |

So the fold removes a real writer defect and costs nothing, and the page still breaks. The
reason is now well established: the carrier paragraphs were never the whole overflow. The
page is over because the flow itself is taller in Google than the model believes, and the
carrier charge (~0.83 pt each) was only part of it.

## Where the accounting stands

| change | LO cost | Google page count |
|---|---|---|
| `autoflow` construct | 183 of 233 worse | fixed on the sample |
| pitch-in-line construct | 48 of 49 worse | fixed on the sample |
| page-ledger shave | debt 63 → 136 | not proven |
| table-row charge | debt 62 → 85 | 36.65 pt, page still 2 |
| line grid | none (LO exact) | **ignored by Google, identical output** |
| **carrier fold** | **none (debt 63 → 63)** | **page still 2** |
| debt ratchet (gate) | none, tools only | — |

Two of these are now committed because they cost nothing: the carrier fold, and the gate's
debt ratchet (`0687bb435`), which closes the hole that let a stamp re-base the debt and made
every PASS unverifiable.

## The honest position on the 191

Six changes have now been measured against the real renderer or the whole corpus, and the
pattern is unambiguous:

1. Anything that rewrites the pitch costs LibreOffice, because LibreOffice is the only
   renderer that reads those bytes as written.
2. Anything that does not rewrite the pitch leaves Google's page taller than the sheet.
3. The one construct that could have squared that circle — the line grid, an absolute length
   both renderers could honour — was measured in Google and is ignored to the hundredth of a
   point.

So the 191 will not be cleared by a construct. The remaining honest routes are:

- **Accept Google's page break** and make the converter produce a page that is inside the
  paper in Google's model, which means scoring `page-count` rows on Google rather than
  LibreOffice. That is a gate change, not an engine change.
- **Fix the documents that have slack** (19_hanging_indent and 315_gazette already come out
  right) and record the flush ones as a known limit with the arithmetic that rules them out.

What must not happen is another engine change that moves 50–180 documents of pixels for a
page count that is not proven in the renderer that matters.
