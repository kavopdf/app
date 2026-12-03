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


def ocr_pdf(path, dpi=120):
    import fitz
    from rapidocr_onnxruntime import RapidOCR
    eng = RapidOCR()
    d = fitz.open(path)
    pages = []
    try:
        for i in range(len(d)):
            page = d[i]
            txt = page.get_text().strip()
            if txt:
                # A page that already has a text layer is not OCR'd: the engine reads it
                # exactly, and an OCR pass over good text can only add error.
                pages.append(None)
                continue
            # 120 DPI, NOT 200. This pod has 2 GB of RAM and no swap; RapidOCR at 200 dpi on an
            # A4 page (1654x2338) died with `onnxruntime ... Add node ... std::bad_alloc`, and the
            # sidecar was never written. Measured 03 Dec: 200 dpi bad_alloc, 120 dpi (993x1403)
            # 12 boxes and "Dear Sir," on the same page. 120 dpi is also above the ~150 dpi the
            # detector resizes to internally, so nothing is lost to the downscale it does anyway.
            pix = page.get_pixmap(dpi=dpi)
            tmp = "/tmp/_ocr_%d_%d.png" % (os.getpid(), i)
            pix.save(tmp)
            try:
                res, _ = eng(tmp)
                pages.append("\n".join(r[1] for r in res) if res else "")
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
            json.dump({"pages": pages}, open(out, "w", encoding="utf-8"), ensure_ascii=False)
            got = sum(1 for x in pages if x)
            print("  %-40s %d page(s), %d with text" % (base[:40], len(pages), got))
            done += 1
        except Exception as e:
            print("  %-40s ERROR %s: %s" % (base[:40], type(e).__name__, e))
    print("ocr-sidecar: %d written, %d skipped (text layer or already done)" % (done, skipped))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
