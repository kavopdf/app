# FINDING — the eight image-only documents now carry their OCR text, and the two instruments disagree about whether that is better

**Run:** 17 Dec, fixer (`:50`). Found while rebuilding the corpus for the paid-residue arm.
**Not caused by the engine change.** `gverify.py --report` puts the arm's blast radius at one document
(`330_cad_drawing_sheet`). This is about what the corpus rebuild put in eight others.

---

## 1. What changed

`hand-note-mixed-03`, `hand-note-plain-02`, `hand-note-ruled-01`, `hand-note-stamp-04`,
`scan-form-clean-05`, `scan-form-shadow-06`, `scan-receipt-07`, `scan-tilted-08` are image-only scans:
the source PDF has no text layer.

* **The corpus as committed before this run** converted each of them to a **0-character** `.docx`.
  `gverify-lo` scored them **41 of 41** — every check passed, because a page with no text matches a
  source with no text.
* **`corpus-convert.py`'s own path** writes an OCR sidecar (`ocr-sidecar.py`, the same OCR the phone
  runs in `ToolsActivity.WordOcr`) and passes it to `ConvertAll`. The rebuild therefore produced
  **517-718 characters** per document — and `gverify-lo` now scores them **38 of 41**, failing
  `05_chars_extra`, `13_text_colours` and `28_clipped_at_edge`: the render carries text the source PDF
  does not.

Measured this run, both legs, on the same engine:

| measure | empty build (committed before) | OCR build (corpus-convert's output) |
|---|---|---|
| LibreOffice, checks passed | **41 of 41** | **38 of 41** |
| LibreOffice, share@5 (`scan-form-clean-05`) | 1.39 | **1.06** |
| LibreOffice, share@5 (`scan-form-shadow-06`) | 0.90 | **0.84** |
| LibreOffice, share@5 (`scan-tilted-08`) | 0.23 | **0.17** |
| LibreOffice, share@5 (`hand-note-ruled-01`) | 14.23 | **13.88** |

**The two instruments point opposite ways.** The pixel measure (share@5, the metric `regress.py` gates
on) is **better** with the OCR text on all four documents compared; the 42-check table is **worse**
because three of its checks compare the render's text against a source that has none.

## 2. What this run did with it

It kept the OCR build. The reasons, in order:

1. It is what the pipeline's own conversion tool produces; the empty documents were the output of a run
   that did not supply the sidecar.
2. It is what the product does on the phone.
3. Nothing got worse on the metric the gate is built on — `regress.py --check` PASS, and all four
   documents' share@5 moved **down**.
4. An empty document is not a faithful copy of a scanned form, whatever a text-vs-text check says.

**What it costs, said plainly: the LibreOffice "pass every check offered" count reads 68 of 238 this
run where the previous table read 76 of 238.** Eight of that difference is this, not the arm. The
Google count is unaffected: 13 of 244 pass, 6 refused, before and after.

## 3. What would overturn this

A measurement showing the OCR text costs the reader something — a Google render where an OCR'd scan
lands on a different page count, or a share@5 rise. Neither is true on the LibreOffice leg today.

## 4. The instrument defect found on the way

`gverify.py`'s `_record_current()` returns **True on the engine stamp alone**, before it ever looks at
the `docxml` hash it also stores. So within one engine, a document whose bytes changed keeps its old
verdict, and `--lo-stale` will not re-measure it. This run had to call `collect_lo(name, force=True)`
directly to get eight rows re-measured after restoring their bytes. The `docxml` comparison that
exists in that function is unreachable whenever the engine matches.

That is worth fixing deliberately — flipping the order would mark every row measured on the current
engine stale the moment a document's bytes move, which is the correct answer but a large re-measure.
It is not fixed here.
