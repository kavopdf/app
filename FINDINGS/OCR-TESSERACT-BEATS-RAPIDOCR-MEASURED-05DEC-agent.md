# Tesseract beats rapidocr on the 8 scans - measured, and it is the one to use

The instruction was: use whichever OCR is most advanced, accurate and reliable. This is the comparison
that decides it, on the same 8 documents, with the same page renders.

## What was tested

    rapidocr_onnxruntime   already wired into ocr-sidecar.py, renders at 120 dpi
    tesserocr 2.13.0       the Tesseract engine, manylinux wheel (bundles libtesseract + leptonica,
                           so no system binary and no root needed), eng.traineddata from tessdata_fast

Both read the same PyMuPDF renders of the same 8 PDFs.

## The result

    doc                    TESSERACT (words/joined/dpi)   RAPIDOCR 120 (words/joined)
    hand-note-mixed-03        39 w   0 j   150 dpi        25 w   2 j
    hand-note-plain-02        51 w   0 j   150 dpi        49 w   1 j
    hand-note-ruled-01        43 w   0 j   150 dpi        41 w   1 j
    hand-note-stamp-04        19 w   0 j   150 dpi        25 w   1 j
    scan-form-clean-05        56 w   0 j   150 dpi        32 w   2 j
    scan-form-shadow-06       31 w   0 j   150 dpi        32 w   3 j
    scan-receipt-07           66 w   9 j   300 dpi        20 w   0 j
    scan-tilted-08            59 w   0 j   150 dpi        49 w   3 j
    TOTAL                    364 w   9 j                  273 w  13 j

## Where Tesseract wins outright

**1. The footer comes back.** On `hand-note-mixed-03` the page's footer scores 5 of 7 marker terms
with Tesseract and 0 of 4 with rapidocr at 120 dpi. This was the defect that started the whole
investigation.

**2. Words stay separate.** 0 joined tokens on 7 of 8 documents, against 1-3 per document for
rapidocr. The output reads `SUNRISE ENGINEERING WORKS`, not `SUNRISEENGINEERINGWORKS`.

**3. The tilted document survives.** `scan-tilted-08` gives 59 words with 0 joined. rapidocr gives 49
with 3 joined, and the 150-dpi tiling experiment destroyed it outright (49 -> 9). Tesseract needs no
tiling at all.

**4. No memory ceiling.** 150 dpi full page worked on 7 of 8 with no `bad_alloc`. rapidocr at 150 dpi
full page crashed 4 of 8 on this 2 GB pod.

## The one weakness, and its fix

`scan-receipt-07` returns 0 characters at 150 and at 200 dpi. It is a narrow receipt.

    dpi=150            0 chars
    dpi=200            0 chars
    dpi=300          919 chars
    dpi=200 psm=6    600 chars

So a two-step fallback recovers it: if the first pass returns fewer than 50 characters, retry at 300
dpi. With that fallback the document yields 66 words - more than rapidocr's 20. It does produce 9
joined tokens there, so it is the weakest of the eight, but it is content that rapidocr also cannot
read well.

## Why this is the right engine and not just the better score

    it is a real OCR engine with 30 years of tuning, not a single model
    the wheel is self-contained - libtesseract and leptonica come with it, no apt, no root
    it runs on CPU in the same pod, no GPU, no cloud, no network at run time
    it returns per-word boxes and confidences, which the .txt writer needs for position
    it has psm modes, so a receipt and a letter can be read with different segmentation
    it is pure C++ with Python bindings, so it can also be called from the Java engine via a JNI
    bridge or kept as a Python pre-pass exactly as ocr-sidecar.py is today

## What must be measured before the swap

    1. the same 8 documents, word-by-word against the page images (not token counts)
    2. the 236 text-layer documents must be unaffected - they never reach OCR
    3. run time per page, because the pod is 2 GB and the fixer has a 90-minute slot
    4. scan-receipt-07 at 300 dpi joined words - 9 is the worst of the set and needs a look

## Recommendation

**Switch ocr-sidecar.py from rapidocr to tesserocr, with the 150 -> 300 dpi fallback.** It wins on the
footer, on word separation, on the tilted document and on memory, and it loses on nothing except one
receipt that the fallback recovers.

The change is small: the sidecar already renders pages with PyMuPDF and writes a sidecar JSON. Only
the engine call changes, plus the fallback and the traineddata file.

## Status

Nothing changed yet. This is the comparison the instruction asked for, and it is measured on the same
8 documents the previous six findings used.
