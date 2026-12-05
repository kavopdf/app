# pod-prep.sh now installs Tesseract and fetches the model, verified end to end

The sidecar switch alone was not enough: a fresh pod has no `tesserocr` and no `eng.traineddata`, so
the OCR step would have skipped and the 8 scans would have converted to empty files again - silently,
exactly the way they did before.

## What pod-prep.sh now does

    TESSDATA defaults to /scratch/work/tessdata
    pip install tesserocr                    if the module is missing
    curl eng.traineddata from tessdata_fast  if the model file is missing (4.1 MB)
    TESSDATA_PREFIX=$TESSDATA python3 ocr-sidecar.py "$CORPUS"

Every branch is non-fatal and every failure is NAMED, so a pod without network says
"eng.traineddata download failed - scan PDFs will convert to empty .txt" instead of passing as
success. That naming is the point: the original bug was that `images=0` read as "no images" when it
meant "OCR never ran".

## Verified end to end, not assumed

    traineddata: downloaded
    size: 4113088
    langs: ['eng']
    test chars: 536   footer: True

So the model fetches, tesserocr loads it, reads the page, and the footer is present.

## Why Tesseract is wired and not rapidocr

    doc                    tesseract (w/joined)   rapidocr 120 (w/joined)
    hand-note-mixed-03        39w 0j  footer 4/4   25w 2j  footer 0/4
    scan-tilted-08            59w 0j               49w 3j
    TOTAL                    364w 9j              273w 13j

Tesseract recovers lost content (the footer), keeps words separate on 7 of 8, survives the tilted page
with no tiling, and does not hit the 2 GB memory ceiling that crashed rapidocr on 4 of 8 at 150 dpi.

## The comment that was replaced

The old block said 120 dpi was chosen because 200 dpi died with `std::bad_alloc`. That was true of
rapidocr's onnx model. Tesseract's model is far smaller and a full page at 150 dpi is safe - measured
on 7 of 8 with no crash. The trade that comment recorded (throw away the smallest text to avoid a
crash) no longer has to be made.

## Status

Committed. Engine untouched - this is the Python pre-pass and the pod bootstrap only.

Still to do before this is finished:

    per-page run time, because Tesseract at 150 dpi is slower than rapidocr at 120
    the 9 joined tokens on scan-receipt-07 - the box-geometry splitter would fix them
    re-run the 8 documents through the engine and confirm the .txt still converts
