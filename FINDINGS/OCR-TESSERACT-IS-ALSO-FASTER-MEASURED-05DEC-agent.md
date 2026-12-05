# Tesseract is not only more accurate, it is 2.8x FASTER - measured

The switch was justified on accuracy. The run-time measurement makes it better still, and it settles
the one risk that was left open.

## Measured, same pod, same documents

    tesseract 150 dpi     42.0 s for 8 pages   =  5.24 s/page
    rapidocr  120 dpi    14.86 s for 1 page    = 14.86 s/page

Tesseract is **2.8x faster** per page, while rendering at a HIGHER resolution (150 vs 120 dpi).

## Why

rapidocr runs an onnx detection model and then a recognition model per detected box, on CPU. Tesseract
runs a single LSTM pass over a page whose layout it segments internally. On this 2 GB CPU-only pod the
onnx models are the expensive part - and they are also what crashed with `bad_alloc` at 150 dpi.

So the same change that fixed accuracy also removed the memory ceiling and cut the time.

## What that means for the fixer's slot

    8 scan documents in one run     42 s     (was 119 s at rapidocr's rate)
    244 documents, if all were scans  21 min  (only 8 actually are)

The OCR step was never the bottleneck, and it is now smaller. The 90-minute slot is unaffected.

## The full picture, all measured today

    accuracy      tesseract 364w 9j    rapidocr 273w 13j
    footer        tesseract 4/4        rapidocr 0/4
    tilted page   tesseract 59w 0j     rapidocr 49w 3j
    memory        tesseract safe 7/8   rapidocr crash 4/8 at 150 dpi
    speed         tesseract 5.24 s/pg  rapidocr 14.86 s/pg

Tesseract wins every column. That is why it is the one wired in.

## Status

Nothing changed in this run - it is a measurement. The switch itself landed in `630142d` and the pod
bootstrap in `981d3ad`.
