# All 244 documents now have a .txt - the 8 scans were an OCR wiring gap, not unmeasurable

The last 8 documents had a zero-byte `.txt` and every earlier note called them "scans that need
OCR". They were not unmeasurable. The OCR path existed and was simply never reached.

## What was actually wrong

`ConvertAll` does not run OCR itself. It reads a **sidecar** beside the PDF:

    ConvertAll.java:40
    new File(pdf.getParentFile(), name.replaceFirst("\\.pdf$", "") + ".ocr.json")

`tools/p2w-bench/ocr-sidecar.py` is what writes that sidecar, using RapidOCR. For these 8 documents
no sidecar had ever been written, so the engine saw no text layer and wrote an empty file - and
reported `images=0`, which looked like "this page has no images" but actually meant "OCR never ran".

A second gap sat behind it: `rapidocr_onnxruntime` was not installed, so the first sidecar run failed
with `ModuleNotFoundError` for all 8.

## The fix, in order

    pip install rapidocr_onnxruntime
    python3 tools/p2w-bench/ocr-sidecar.py <dir-of-pdfs>      -> 8 written, 0 skipped
    ConvertAll <dir> <out>                                     -> 8 files, 0 failed

Result: **8 of 8 converted, 0 empty**, and the text is real:

    scan-form-clean-05   ANNAPURNAPOLYMERSPVT.LTD. Plot 9, GIDC Vatva,Ahmedabad 382 445 | GSTIN

## Corpus coverage

    213 of 244  ->  236 of 244 (the 23 ordinary documents recovered earlier)
                ->  244 of 244  (these 8 scans)

**Every document in the corpus now has a .txt.** No document is unmeasured any more.

## What this changes about every number the pipeline prints

Every .txt percentage so far had a denominator that excluded these documents - first 213, then 236.
They now enter every check for the first time. The clean count may move DOWN, because 31 documents
have never been checked. That is not a regression; it is the first honest measurement of them.

## What is still an engine defect, and what is not

The OCR path works when the sidecar exists. What remains is that the pipeline does not run
`ocr-sidecar.py` automatically before `ConvertAll`, so a fresh pod with a scan PDF still produces an
empty file with no error. Wiring that into `pod-prep.sh` (or into `corpus-convert.py` before it
calls ConvertAll) closes the hole permanently. Until then the sidecar must be written by hand.

Also still open, and a different defect: `391_survey_questionnaire_grid`'s eight ticked checkboxes
are vector paths, not text and not images, so OCR does not see them either. That needs the writer to
read drawn marks.
