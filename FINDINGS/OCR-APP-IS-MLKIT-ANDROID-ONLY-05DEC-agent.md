# Verified: the app's OCR is Google ML Kit, so it CANNOT run in the automation

Question asked: why not use our own tool's OCR in the automation? Answered from the code, not from
memory.

## What the app actually uses

    app/build.gradle:129   implementation 'com.google.mlkit:text-recognition:16.0.1'
    app/build.gradle:127   // On-device OCR. The model is bundled in the APK: fully offline, no

Google ML Kit text recognition. The model is bundled in the APK and runs on-device, which is why it
works offline on the phone and why it was tested and found accurate there.

## Why it cannot be reused in the pod

**1. It is an Android AAR.** ML Kit needs an Android runtime - `Context`, `Bitmap`, a `ContentResolver`.
The automation is a Linux pod running a plain JVM (`ConvertAll`, PDFBox fork) and Python. There is no
`android.*` there at all, so the class cannot even load.

**2. There is no desktop build of ML Kit.** Google ships it for Android and iOS. There is no JVM or
Linux distribution of `text-recognition`, so it cannot be dropped into the pod the way a pure-Java
library could.

**3. Its output shape is also wrong for this job.** ML Kit returns recognised text and bounding boxes
for display and editing. The `.txt` writer needs per-glyph or per-word geometry (x, y, size) to place
content on its grid. Even a perfect text-only result would not be enough.

## So the earlier "maybe it can be reused" branch is closed

The condition was: if the app's OCR is pure-Java, extract it into a desktop module and wire it into
`ConvertAll`. It is not pure-Java. It is ML Kit. That branch does not exist.

## What that means

The automation must have its own OCR, and its accuracy must be verified separately from the app's.
The app's OCR being accurate on the phone proves nothing about the pod path - they are two different
implementations, and the user's own test was on the on-device one.

The pod currently uses `rapidocr_onnxruntime` via `tools/p2w-bench/ocr-sidecar.py`. It runs - 8 of 8
scan documents converted, coverage 213 -> 244 of 244. Its ACCURACY is not yet measured, and the one
sample inspected showed word spacing compressed: `ANNAPURNAPOLYMERSPVT.LTD.` should be
`ANNAPURNA POLYMER SPVT. LTD.`.

## The options, stated honestly

    keep rapidocr          free, offline, already wired. Accuracy unmeasured; one sample shows joined words.
    Tesseract (tess4j)     pure-Java, so it CAN run in the pod next to ConvertAll. Needs measuring
                           against the same 8 scans before it is preferred over rapidocr.
    ML Kit cloud / Vision  would match the app closely but needs network and credentials on every run,
                           and the pod path is offline by design.

The next step is a measurement, not a change: run the 8 scan documents through rapidocr and through
Tesseract, and score both word-by-word against the page images. Whichever wins gets wired.

## Status

Nothing changed. This is a verification finding only. The repo was re-cloned after a sandbox reset;
the tree is at origin/main.
