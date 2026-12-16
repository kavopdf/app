# The whole corpus, measured on the engine in the tree, for the first time since the engine moved

**Run:** 17 Dec 2026, relay fixer, slot claimed 03:17 IST.
**Engine in the tree:** `cc26032089ec6e51`.

## What was wrong

`gverify.py --report` at the start of this run printed:

    244 record(s) in the store, 0 of them measured on the engine in the tree (cc26032089ec6e51)
    NOT BUILT HERE: 244 of 244 verdict(s) carry a word/document.xml hash whose .docx is not on this pod

OWNERSHIP.md §4b: an unmeasured tree means no number about the corpus is true right now, and
re-measuring is the only work. Both halves of the measurement were missing - the corpus had never
been converted on this pod, so neither the page-count leg nor the 42-check leg could run.

## What was done, in order

1. `bash tools/p2w-bench/corpus-fetch.sh` -> **244 PDFs, 244 scored in RANKING.csv, 0 missing.**
2. `bash tools/p2w-bench/build-engine.sh` -> engine built, ConvertAll ready (7 s, JDK 17 fetched
   from Adoptium, PDFBox-Android 2.0.27.0 from Maven).
3. `python3 tools/p2w-bench/corpus-convert.py --ensure -j 6` -> **244 converted in 1.6 min**,
   cached for engine `cc26032089ec6e51`.
4. The whole-corpus Google page-count leg, `gpage-all.leg`, release `p2w-relay17dec-full244`,
   suffix `r17f`, concurrency 10, 244 .docx uploaded as release assets first. **244 of 244
   measured, 0 unmeasured, ~12 min wall clock, 3.5 s a document.** Each record carries
   `docx_content_sha256`, so the page count says which bytes produced it.

## The numbers

    Google page-count refusals on cc26032089ec6e51 : 7 of 244
    LibreOffice page-count refusals              : 0 of 244

    gverify.py --report after the build:
      236 verified | 13 pass every check offered | 216 fail at least one | 7 refused (page count)
      current against the engine in the tree (cc26032089ec6e51): google 236 of 236, libreoffice 244 of 244

The 7:

| stem | source | Google | surplus |
|---|---:|---:|---:|
| 041122-Account_Opening_Form | 9 | 12 | +3 |
| Account_Opening_Form_Fillable_filled | 9 | 12 | +3 |
| Prakashan_Print_Fidelity_Handbook | 10 | 12 | +2 |
| 330_cad_drawing_sheet | 1 | 2 | +1 |
| eq-matrix-05 | 1 | 2 | +1 |
| itr-computation-with-slab-table | 1 | 2 | +1 |
| script-devanagari-heavy-08 | 1 | 2 | +1 |

All seven were measured on the tree engine's own bytes today. Every one of them still refuses: the
engine has not cleared any of them, and no fix landed since 14 Dec has moved them.

## Two things this settles and one it does not

* `benchmarks/GOOGLE-PAGES.json` said **15** refused on engine `ee5a5b45773ee07f` (14 Dec). On the
  tree engine it is **7**. That is a measured fall, not a reclassification: the same instrument, the
  same 244 documents, a newer engine.
* The 15 Dec audit's `14 / 14 / 19` for `041122` / `Fillable` / `Prakashan` does **not** reproduce.
  Measured today on `cc26032089ec6e51`: **12 / 12 / 12**, each with a recorded
  `docx_content_sha256`. The 15 Dec figure describes different bytes, exactly as that audit's own
  note about `word/document.xml` differing from every published build says.
* **Not settled:** the 8 image-only documents (`hand-note-*`, `scan-*`) whose `word/document.xml`
  moved. Their OCR sidecar could not be produced on this pod - `ocr-sidecar.py` needs `tesserocr`,
  which is not installed and cannot be installed here (no apt, no system leptonica). Their **page
  counts are fresh** (measured today, none refused); their **42-check verdicts are stale** and
  `gverify.py --report` queues them for re-measure. Recorded in BLOCKERS.md. This does not touch
  STAGE A, which is decided by page count alone.
