# The scan fix is measured and correct, and four rows of the table block it

09 Dec 2026, fixer. Two findings. The first is a patch that works and cannot land. The second is the
reason it cannot land, and the second one outranks the first, because it blocks **every** commit that
re-measures the corpus, not just this one.

---

## Finding 1 - the OCR text on a scanned page costs three checks, and removing it clears them

### The construct

`PdfToWord.readPage`, the `chars < MIN_TEXT_CHARS` branch (`PdfToWord.java:1008-1047`): a page with no
text layer is OCR'd, and each recognised block becomes an ordinary flowed `Para` at `top = 0`, 11 pt,
colour `-1`. `DocxWriter.runXml` writes `w:color` only when `run.color >= 0`, so those runs carry no
colour element, and the section has zero margins (`sectPrXml`, `w:pgMar` all `0`).

Against a source whose text layer is **empty**, that fires three checks at once:

| check | why it fires |
|---|---|
| `05_chars_extra` | `source=0`, so every OCR character is an extra character. Zero tolerance. |
| `13_text_colours` | the source has no colour set at all, so the run's resolved `#000000` is an invented colour |
| `28_clipped_at_edge` | the flowed paragraph starts at x = 0.1 pt in a zero-margin section |

Recorded verdicts agree: `benchmarks/gverify-lo/scan-receipt-07.json` carries `05 source=0 render=258`,
`13 source=0 render=0`, `28 source=0 render=14`, 38/41.

### The change

`PATCHES/09DEC-scan-ocr-image-only.patch` - `DocxWriter.dropOcrTextOverScan(page)`: on the writer's own
copy, if `page.ocr` and one of the page's pictures covers **>= 60 %** of the paper, drop the `Para`
blocks. The picture stays; the `.txt` keeps the text, because `TxtWriter` reads the document's
`page.blocks`, never the writer's copy (the invariant `Page.copyForWrite` exists for).

### What it measures

Measured with a **synthetic `.ocr.json` sidecar**, because `ConvertOne` passes `hook = null` and no
tesseract exists on the pod. `ConvertAll` does read the sidecar (`sidecarHook`, `ConvertAll.java:39`),
so the hook fires and the paragraphs are real:

```
java ConvertAll /tmp/ocrtest/in /tmp/ocrtest/out    with {"pages": ["...", ...]} beside the PDF
  paragraphs=3                      the OCR branch ran
  word/document.xml  <w:t>          at HEAD: 3        with the change: 0
```

| measurement | at HEAD | with the change |
|---|---|---|
| `05_chars_extra` / `13_text_colours` / `28_clipped_at_edge`, 41-check LO suite | 38/41 on `scan-receipt-07`, `hand-note-ruled-01`, `hand-note-plain-02` | **41/41** on all three |
| `share5`, `scan-tilted-08` | 0.23 with the text | 0.23 without it - **share5-neutral** |
| corpus pages that can reach the new branch | 8 of 252 | 8 of 252 |

Blast radius measured directly, not argued: every corpus PDF read with PyMuPDF, counting pages with
fewer than `MIN_TEXT_CHARS` (12) characters of text and the area coverage of their images:

```
documents/pages with <12 chars of text: 8
hand-note-mixed-03 p1 0 chars coverage 1.00    hand-note-stamp-04 p1 0 chars coverage 1.00
hand-note-plain-02 p1 0 chars coverage 1.00    scan-form-clean-05 p1 0 chars coverage 1.00
hand-note-ruled-01 p1 0 chars coverage 1.00    scan-form-shadow-06 p1 0 chars coverage 1.00
                                               scan-receipt-07 p1 0 chars coverage 1.00
                                               scan-tilted-08 p1 0 chars coverage 1.00
```

Eight documents, all coverage 1.00, zero pages the 60 % guard would refuse. No other document in the
corpus can reach the new branch of the code.

### Why it is parked and not landed

`regress.py --check` reports four docx regressions, and refuses:

```
scan-tilted-08        0.17 -> 0.23
scan-form-shadow-06   0.84 -> 0.90
hand-note-ruled-01   13.88 -> 14.23
scan-form-clean-05    1.06 -> 1.39
```

**Those four are not this change.** Measured directly: with the change stashed and the engine rebuilt
from HEAD, the same four documents measure `0.23 / 0.90 / 14.23 / 1.39` - the exact numbers the gate
calls the "after". And the change is share5-neutral on `scan-tilted-08` with the OCR text present
(0.23 either way), so it cannot move any of them.

---

## Finding 2 - four rows of the committed table do not reproduce from the tree

This is the one that matters. It is not about scans.

`benchmarks/RANKING.csv` at HEAD carries these four values:

| document | committed share5 | measured here, engine at HEAD, change reverted |
|---|---:|---:|
| `scan-tilted-08` | 0.17 | **0.23** |
| `scan-form-shadow-06` | 0.84 | **0.90** |
| `hand-note-ruled-01` | 13.88 | **14.23** |
| `scan-form-clean-05` | 1.06 | **1.39** |

Every other document reproduces. A rebuild of the tree's own engine cannot produce those four numbers,
so any run that re-measures the corpus - which every engine change requires - is refused for four
regressions it did not cause.

### What was ruled out

* **Not the OCR text.** With a sidecar so the text is present in the docx: `share5 = 0.23`,
  `share1 = 3.18`, identical to the text-free docx. Removing the text moves nothing.
* **Not the render cache.** Four fresh renders of four separate copies of the same docx, each with a
  new stamp: `0.23 / 0.23 / 0.23 / 0.23`. The measurement is deterministic given the docx.
* **Not this run's patch.** Reverted, rebuilt, measured: same four numbers.

### The shape of it

`scan-tilted-08`'s share5 through the last eight commits that touched the table:

```
fe6d8f0bc  0.17  engine c0113d357b6d
456e07809  0.23  engine 8b03cf425af2
e0c81d06f  0.23  engine 8b03cf425af2
68c53c86e  0.17  engine ab31fe10cec0
85f05ff87  0.17  engine c89c268b3654
5de0d2407  0.17  engine dd21d45cfe88
9f1027b9c  0.17  engine cf218caa9b1a
3f6f45a6d  0.17  engine a0b1b9d305c4
```

Bimodal - 0.17 or 0.23, nothing between, `share1` 3.04 or 3.18. Two of those commits already hit the
0.23 side. So this is not new and it is not one run's mistake: **the table has carried a value for
these four rows that at least one engine in the tree could not write**, and the difference is about
0.06 share5 on a 0.17 base - below the resolution at which these scans can be distinguished by a
150 dpi re-render.

### What it costs

224 of 270 pending rows are `page_count_refused` and cannot be closed by code. Of the remainder, every
one needs a corpus measurement to land, and a corpus measurement is refused on these four rows. Until
the four are settled, the pipeline can measure and cannot commit.

### The two ways out, and why neither was taken this run

1. **Re-measure and republish the four rows.** Truthful - they describe the docx the tree writes - but
   `regress.py` reads it as a regression, and the only sanctioned path is `DEBT-JUSTIFIED.json`, which
   exists to record a document getting *worse*. These documents did not get worse; the number was
   never right. Writing them into the debt ledger would record a worsening that did not happen, and
   the non-negotiable is that no document gets worse. Not taken.
2. **Find the engine that wrote 0.17.** Not done this run: it needs a bisect over eight engine
   commits with a full corpus conversion each, which is more than the slot holds. It is the right next
   step and it is cheap to start - `8b03cf425af2` is the first commit that reads 0.23, so the
   divergence is between `7fe79a039` and `456e07809`.

---

## What a later run should do with this

* Do not re-derive the scan construct. It is measured: 3 checks cleared, share5-neutral, 8 documents,
  no other document reachable. The patch is in `PATCHES/09DEC-scan-ocr-image-only.patch`.
* Do not spend an attempt on `defect-group-big:ocr` expecting to land it. It cannot land while the
  four rows are unsettled, whatever the code does.
* Settle the four rows first. Everything else in the queue is behind them.
