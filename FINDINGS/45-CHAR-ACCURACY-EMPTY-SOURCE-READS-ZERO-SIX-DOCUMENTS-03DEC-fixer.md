# `45_char_accuracy` charged 0 % to a document whose source and render are both empty

**03 Dec 2026 · fixer · engine e2e92d44fae74de4 · instrument change, no engine change**

## What I believed

That the six documents failing `45_char_accuracy` and nothing else — `hand-note-plain-02`,
`hand-note-ruled-01`, `scan-form-clean-05`, `scan-form-shadow-06`, `scan-receipt-07`,
`scan-tilted-08` — were a text-conversion defect worth a run: six documents, one check,
the third-largest one-away population in the Google store.

## What I measured

**The corpus has eight PDFs with no text layer at all.** Read with PyMuPDF over
`/scratch/work/p2w/corpus/*.pdf`, characters of extracted text after strip:

| document | source PDF characters |
|:--|--:|
| hand-note-mixed-03, hand-note-plain-02, hand-note-ruled-01, hand-note-stamp-04, scan-form-clean-05, scan-form-shadow-06, scan-receipt-07, scan-tilted-08 | **0** |

**The engine's `.txt` for each of them is 0 bytes.** So the source describes nothing and the
built `.txt` describes the same nothing. That is a match.

**Google's export of the same `.docx` is also empty.** Measured on two of the six, end to end,
in the verify folder `kavopdf-verify-213` (`1qAl4xzzU-FOl6E2nAv8PuZ6GaBpjsXCA`):

| document | Google `.txt` export | Google `.pdf` export | `verify_google.py` before | after |
|:--|--:|--:|:--|:--|
| hand-note-plain-02 | **3 bytes** (UTF-8 BOM only) | 2 552 179 B | 41/42 **FAIL** `45_char_accuracy source=100 render=0` | **42/42 PASS** |
| scan-tilted-08 | **3 bytes** (UTF-8 BOM only) | 2 206 008 B | 41/42 **FAIL** `45_char_accuracy source=100 render=0` | **42/42 PASS** |

"before" is `git show HEAD:tools/p2w-bench/verify_google.py`; "after" is the working tree. Same
source PDF, same Google render, same engine `.docx`, one line of the instrument different.

## What is now true

The verdict was arithmetic, not a defect:

    common = sum((Counter(s_cs) & Counter(g_cs)).values())
    ratio  = round(100 * common / max(1, max(len(s_cs), len(g_cs))))
    c["45_char_accuracy"] = (100, ratio, ratio >= 97)

With both sides empty, `common = 0` and the denominator is `max(1, 0) = 1`, so the ratio is
**0 %** and the check fails a document it agrees with perfectly. The `max(1, ...)` is there to
stop a divide-by-zero and it silently turned "no glyphs on either side" into "nothing matched".

The fix is one condition: when **both** sides carry no glyphs, the ratio is 100. It cannot
flatter a real failure, because it fires only when both are empty:

| case | before | after |
|:--|--:|--:|
| empty / empty | 0 | **100** |
| text / empty (text lost) | 0 | 0 |
| empty / text (text invented) | 0 | 0 |
| identical | 100 | 100 |

`regress.py --check` PASS after the change (docx and txt legs, engine `6c932780c45671c4`).

**Scope: six documents** in the Google store fail `45_char_accuracy` and nothing else, and all
six are image-only. The other two image-only PDFs (`hand-note-mixed-03`, `hand-note-stamp-04`)
fail other checks and stay failing — this change does not make them clean.

**Two of the six are re-measured in Google and both go 41/42 → 42/42.** The other four are the
same construct (0-character source, BOM-only export, same check set `391531-1796266945`) and are
**predicted, not measured**. The next run should re-measure them rather than count them.

## What this does not say

A scan passing `45_char_accuracy` is not a scan being *verified*. The check now says, correctly,
that the render's text matches the source's text — and both are empty, so it has nothing to say
about the image. What actually distinguishes a good scan conversion is whether the picture
survived, which is `15_stamp_on_scanned_page` and the visual SSIM, not this check. The honest
reading of a green `45_char_accuracy` on an image-only PDF is "this check does not apply",
and the corpus's own goal for those documents rests on the other checks.

This is the third instrument fault of the same shape found in this pipeline — a check answering
a question the document cannot be asked. The other two: `18_displacement` reading a 619.5 pt
displacement from a mis-paired footnote (`verify_google.py:5886-5891`), and `25_invisible_text`
being unable to fail after the sheet filter (24 Nov).

## What would prove this wrong

A document whose source text layer is empty, whose Google export is non-empty, and which this
change turns from FAIL to PASS. The guard fires only when `g_cs` is empty too, so such a
document would still read 0 — but if one exists it means Google OCRs the image on import and
the empty-export measurement above is not general.

## Reproduce

    python3 -c "import pymupdf;d=pymupdf.open('/scratch/work/p2w/corpus/hand-note-plain-02.pdf');print(len(''.join(p.get_text() for p in d)))"   # 0
    wc -c /scratch/work/p2w/out/hand-note-plain-02.txt                                                                                            # 0
    # Google .txt export of relay-probe-handnote-gdoc: 3 bytes, od -c -> 357 273 277 (BOM)
    python3 tools/p2w-bench/verify_google.py /scratch/work/p2w/corpus/hand-note-plain-02.pdf <google-export.pdf> --docx /scratch/work/p2w/out/hand-note-plain-02.docx
