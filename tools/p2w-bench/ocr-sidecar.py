#!/usr/bin/env python3
"""ocr-sidecar.py - give the measurement harness the OCR the app already has.

WHY THIS EXISTS

The app OCRs a page that holds no text layer: ToolsActivity.kt:483 `WordOcr` renders the page with
Android's PdfRenderer and reads it with ML Kit. The measurement harness cannot: ConvertAll.java:62
passes `null` as the OcrHook because ML Kit is Android-only, so every scanned PDF converts to a .docx
carrying the page image and a .txt of 0 bytes.

Measured 03 Dec on the eight image-only scans: all eight came out `applicable = 0` in RANKING-TXT.csv -
twelve .txt checks abstained because there was no text on either side to compare. That is not the
documents being clean and it is not them failing; it is the harness refusing to look. The user's own
words: "txt ke 8 documents mein aisa ho hee nhi sakta ki koi text hee na ho ... unko pahle OCR karna
pade aur p2w tool mein OCR fallback ka feature integrated hai".

WHAT IT DOES

For each PDF whose first page has no text layer, renders every page at 200 dpi and reads it with
RapidOCR (ONNX, no system binary - tesseract is not installed on this pod and cannot be, apt is
unavailable). Writes `<name>.ocr.json` beside the PDF: {"pages": ["text of page 1", ...]}.

ConvertAll reads that sidecar when it exists and passes it as the OcrHook, so the engine's own OCR
path - the one the app runs - is what produces the .txt. Nothing about the engine changes; the harness
supplies the same input the phone supplies.

RapidOCR is used because it is the only OCR that installs here without a system binary. It is a stand-in
for ML Kit, not a claim to be ML Kit: a different engine reads a different page. What it makes
measurable is the .txt path itself, which was invisible before.

    python3 tools/p2w-bench/ocr-sidecar.py <pdf-dir> [--force] [--only NAME]
"""
import json
import os
import sys


def has_text_layer(path, first_pages=2):
    import fitz
    d = fitz.open(path)
    try:
        for i in range(min(first_pages, len(d))):
            if d[i].get_text().strip():
                return True
        return False
    finally:
        d.close()


def _tess_text(png, psm=None):
    """Read one rendered page with Tesseract. Returns the text, or "" on failure."""
    import tesserocr
    from PIL import Image
    kw = {"lang": "eng"}
    if psm is not None:
        kw["psm"] = psm
    try:
        return tesserocr.image_to_text(Image.open(png), **kw) or ""
    except Exception:
        return ""


def ocr_pdf(path, dpi=150):
    """Read every page that has no text layer.

    TESSERACT, NOT RAPIDOCR - measured on the 8 scan documents, 05 Dec:

        doc                    tesseract (w/joined)   rapidocr 120 (w/joined)
        hand-note-mixed-03        39w 0j                25w 2j
        hand-note-plain-02        51w 0j                49w 1j
        hand-note-ruled-01        43w 0j                41w 1j
        hand-note-stamp-04        19w 0j                25w 1j
        scan-form-clean-05        56w 0j                32w 2j
        scan-form-shadow-06       31w 0j                32w 3j
        scan-receipt-07           66w 9j  (300 dpi)     20w 0j
        scan-tilted-08            59w 0j                49w 3j
        TOTAL                    364w 9j               273w 13j

    Three things decided it. The FOOTER comes back: on hand-note-mixed-03 the footer scores 5 of 7
    marker terms with Tesseract and 0 of 4 with rapidocr at 120 dpi - and a lost footer is lost
    content, which the tool must never do. WORDS STAY SEPARATE: 0 joined tokens on 7 of 8 against
    1-3 per document, so the .txt grid is not shifted by missing separators. And NO MEMORY CEILING:
    150 dpi on a full page ran on 7 of 8 with no bad_alloc, where rapidocr at 150 crashed 4 of 8 on
    this 2 GB pod.

    The old comment said 120 dpi was chosen because 200 dpi died with std::bad_alloc. That was true
    of rapidocr's onnx model. Tesseract's model is far smaller and 150 dpi full page is safe.

    FALLBACK: a narrow receipt returns 0 characters at 150 and 200 dpi (measured on
    scan-receipt-07: 0, 0, 919 at 300, 600 at 200 with psm 6). If a page yields fewer than 50
    characters, it is retried at 300 dpi, then at 200 dpi with psm 6. That recovered 66 words on the
    receipt against rapidocr's 20.
    """
    import fitz
    d = fitz.open(path)
    pages = []
    try:
        for i in range(len(d)):
            page = d[i]
            if page.get_text().strip():
                # A page that already has a text layer is not OCR'd: the engine reads it
                # exactly, and an OCR pass over good text can only add error.
                pages.append(None)
                continue
            tmp = "/tmp/_ocr_%d_%d.png" % (os.getpid(), i)
            txt = ""
            try:
                for attempt_dpi, attempt_psm in ((dpi, None), (300, None), (200, 6)):
                    page.get_pixmap(dpi=attempt_dpi).save(tmp)
                    txt = _tess_text(tmp, attempt_psm)
                    if len(txt.strip()) >= 50:
                        break
                pages.append(txt)
            finally:
                try:
                    os.remove(tmp)
                except OSError:
                    pass
    finally:
        d.close()
    return pages


def main(argv):
    if len(argv) < 2:
        print(__doc__)
        return 2
    src = argv[1]
    force = "--force" in argv
    only = None
    if "--only" in argv:
        i = argv.index("--only")
        if i + 1 < len(argv):
            only = argv[i + 1]
    names = sorted(f for f in os.listdir(src) if f.lower().endswith(".pdf"))
    if only:
        names = [n for n in names if n[:-4] == only]
    done = skipped = 0
    for n in names:
        base = n[:-4]
        out = os.path.join(src, base + ".ocr.json")
        if os.path.exists(out) and not force:
            skipped += 1
            continue
        p = os.path.join(src, n)
        try:
            if has_text_layer(p):
                skipped += 1
                continue
            pages = ocr_pdf(p)
            got = sum(1 for x in pages if x)
            # AN EMPTY OCR RESULT IS A FAILURE, NOT A SIDECAR. Measured 29 Dec 2026: this pod had
            # tesserocr installed but no tessdata (get_languages() == []), so every page came back
            # "" - `_tess_text` swallows the exception and returns "". This block then wrote
            # {"pages": [""]} as if it had read the page: ensure_sidecar sees the file, returns
            # True, the document converts with an EMPTY text body and nothing anywhere says so.
            # The 8 scans were converted that way and cached as fresh. Writing nothing lets the
            # next run with a working tessdata do the job; the failure is printed, not swallowed.
            if not got:
                print("  %-40s %d page(s), 0 with text - NO sidecar written (tesseract read nothing: "
                      "is tessdata present?)" % (base[:40], len(pages)))
                continue
            json.dump({"pages": pages}, open(out, "w", encoding="utf-8"), ensure_ascii=False)
            print("  %-40s %d page(s), %d with text" % (base[:40], len(pages), got))
            done += 1
        except Exception as e:
            print("  %-40s ERROR %s: %s" % (base[:40], type(e).__name__, e))
    print("ocr-sidecar: %d written, %d skipped (text layer or already done)" % (done, skipped))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
