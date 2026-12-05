# The eight `[txt-unmeasured]` documents — verdict per document

**Corpus:** `kavopdf/app` @ `a4a273f`, documents under `benchmarks/corpus-extra/`.
**Subject:** `hand-note-mixed-03`, `hand-note-plain-02`, `hand-note-ruled-01`, `hand-note-stamp-04`,
`scan-form-clean-05`, `scan-form-shadow-06`, `scan-receipt-07`, `scan-tilted-08`.
**Task:** decide, with numbers, whether `applicable = 0` on each of them is an engine defect or a
legitimately inapplicable check. Nothing under `tools/p2w-bench/` or the engine was modified
(`git status` clean before and after).

---

## 1. Headline

**All 8 are category (a) — engine defect at the output level. None is (b). None is (c).**

Every one of the eight pages carries 41–92 words of plainly readable text. The PDF has no text
layer, so the engine writes a **0-byte** `.txt`; the page image it *did* read is dropped on the floor
by the `.txt` writer. A `.txt` of 0 bytes does not describe a document with ~500 characters of
letterhead, form fields and totals on it.

The narrow, defensible version of the current note — "a scanned page has no text layer, and the .txt
half cannot score what it cannot read" — is true of the *instrument*, and is the reason the
abstention is honest rather than a false pass. It is not true of the *document*. That distinction is
the whole finding, and it is why the correct label is "engine writes nothing for a page whose content
is an image", not "there is nothing to compare".

Second finding, and the one that changes the remedy: **`applicable` is computed from the source PDF,
not from the `.txt`.** Writing OCR text into the `.txt` leaves `applicable` at 0. The prescription in
`pending.py` — "OCR, then re-measure" — is a no-op unless the OCR text reaches the *source side*
(an OCR'd PDF, or a source-side OCR fallback inside `verify_txt.py`). Measured below.

---

## 2. How `applicable` becomes 0

`verify_txt.py` publishes a per-check applicability flag alongside each check, and the verdict line
counts only the checks that judged something (`verify_txt.py:2227`):

```python
verdict = "FAIL" if failed else ("PASS" if judged else "NOT MEASURED")
```

The source side is `glyph_truth(src_pdf)` → `src_text`, plus `_src_pages()` / `_src_runs()` for the
geometry checks. For an image-only page all of those are empty, and each check abstains on its own
source-side emptiness:

| check | why it abstains on an image-only page |
|---|---|
| t01_word_accuracy | `if sw:` … `else: c[...] = (0, 100, True, False)` — `verify_txt.py:1633` |
| t02_position | needs unique source/text pairs; no drawn cells, no pairs |
| t03_symbols | `len(s_sym) > 0` is the flag — `verify_txt.py:1674` |
| t04_structure | `if src_lines and src_segs and lines:` … `else: (…, True, False)` — `verify_txt.py:1706` |
| t06, t07, t08, t09, t10, t11, t12, t13 | same shape: no source glyphs, no source lines, no symbols |

12 of 12 abstain ⇒ `applicable = 0` ⇒ `RANKING-TXT.csv` records
`applicable=0, passed=0, failed=0, abstained=12`, which is exactly what all eight rows say. `pending.py`
then reads that column (`int(r.get("applicable") or 0) == 0`) and lists the eight as `[txt-unmeasured]`.

**Reproduced:** running the shipped verifier against each of the eight sources with an empty `.txt`
prints `0/12 applicable, 0 passed, 12 abstained  NOT MEASURED` for all eight — the same row the table
holds. The 05 Dec comment at `verify_txt.py:2222` names this same set of eight and this same number.

## 3. Why the `.txt` is 0 bytes (engine-side chain, code-verified)

1. `PdfToWord.attachPictures()` adds the page's image to the page model as a block:
   `page.blocks.add(pic)` where `pic` is a `DocxWriter.Picture` (`PdfToWord.java:7095`). The page is
   not dropped and the image is not lost — it reaches the `.docx` path.
2. `TxtWriter.write()` iterates the same blocks and keeps only text:
   `if (!(block instanceof Piece) && !(block instanceof PdfToWord.Para)) continue;`
   (`TxtWriter.java:152`). A `Picture` is skipped.
3. Page separators (`\f\n`) are emitted only for page 2 onward (`TxtWriter.java:105-116`), so a
   one-page document contributes no separator either. `sb` stays empty and the file is written as
   **0 bytes**.
4. There is no OCR anywhere on this path: `grep -r ocr app/src/main/java` returns the app's separate
   `OcrActivity` / `ImageOcrActivity` tools only — the capability exists in the product and is not
   wired into `PdfToWord` / `TxtWriter`.

`pending.py`'s own docstring states the same: "the PDF has zero extractable text, the .txt is 0 bytes".

---

## 4. The table

Source chars: `page.get_text()` length, per page (PyMuPDF 1.28.6, 1 page each, 1 full-page image,
**0 fonts** in every file). Engine `.txt` chars: 0, from the chain in §3 plus the 12/12 abstention
recorded in `RANKING-TXT.csv`. OCR: RapidOCR (ONNX) on a 300 DPI render, `dpi=300` → 2481×3507 px.
Confidence is the mean of the OCR box scores; every box in all eight scored ≥ 0.8.

| document | source text chars | engine .txt chars | OCR chars / words / lines | OCR mean conf | category | what would close it |
|---|---|---|---|---|---|---|
| hand-note-mixed-03 | 0 | 0 | 498 / 65 / 14 | 0.973 | **a** | OCR in the p2w path, or a non-empty image marker in the `.txt` |
| hand-note-plain-02 | 0 | 0 | 503 / 92 / 15 | 0.962 | **a** | same |
| hand-note-ruled-01 | 0 | 0 | 432 / 78 / 12 | 0.958 | **a** | same |
| hand-note-stamp-04 | 0 | 0 | 272 / 49 / 9 | 0.977 | **a** | same (OCR also misses ~3 lines: see §5) |
| scan-form-clean-05 | 0 | 0 | 645 / 72 / 40 | 0.980 | **a** | same |
| scan-form-shadow-06 | 0 | 0 | 658 / 87 / 40 | 0.965 | **a** | same |
| scan-receipt-07 | 0 | 0 | 340 / 55 / 28 | 0.953 | **a** | same |
| scan-tilted-08 | 0 | 0 | 647 / 41 / 18 | 0.973 | **a** | same |

Category counts: **(a) 8 / (b) 0 / (c) 0**.

OCR samples (first two lines each, verbatim):

- hand-note-mixed-03: `SUNRISEENGINEERINGWORKS` / `Plot14,MIDCPhaseIl,Aurangabad431136|GSTIN27ABLFS4821K1Z9`
- hand-note-plain-02: `To` / `The Manager,`
- hand-note-ruled-01: `Dear Sir,` / `I am writing to confirm that the cement bags`
- hand-note-stamp-04: `PAID` / `25 NOV2026`
- scan-form-clean-05: `ANNAPURNAPOLYMERSPVT.LTD.` / `Plot9,GIDCVatva,Ahmedabad382445|GSTIN24AAACA1234B1Z6`
- scan-form-shadow-06: `ANNAPURNA POLYMERS PVT.LTD.` / `Plot9.GIDCVatva,Ahmedabad382445|GSTIN24AAACA1234B1Z6`
- scan-receipt-07: `SHREE SAI MEDICAL` / `Near Bus Stand, Kalyan (W)`
- scan-tilted-08: `1stFloor,Raviwar Peth,` / `Pune411002`

---

## 5. One paragraph per document

**hand-note-mixed-03 — (a).** A letterhead letter from Sunrise Engineering Works, body set in a
handwriting-style face, fully legible: "The material against the above order was received today in
good condition…". Source text layer 0 chars, 0 fonts, one full-page image; engine `.txt` 0 bytes.
OCR at 300 DPI returns 65 words / 498 chars over 14 boxes at mean confidence 0.973, all boxes ≥ 0.8,
including the GSTIN and the reference line. Nothing about this page is unmeasurable: the `.txt`
describes none of it because the writer drops the picture block. *Closes with* OCR on the conversion
path (or, minimally, a marker line so the file is not 0 bytes and `t10_page_completeness` can see the
page).

**hand-note-plain-02 — (a).** A four-paragraph handwritten-style letter to a shop manager about a
credit extension. 0 source chars; 0-byte `.txt`. OCR recovers 92 words / 503 chars in 15 boxes at
mean 0.962 — the highest word count of the eight — including "Sub : Request for extension of credit
period". This is the cleanest disproof of "there is no text to compare": the page has ~92 words of
prose and the tool that is supposed to describe it produced an empty file. *Closes with* OCR, as above.

**hand-note-ruled-01 — (a).** Ruled-paper note, 11 lines of legible handwriting-style text ("I am
writing to confirm that the cement bags received on 24 November were short by eleven bags…"). 0
source chars; 0-byte `.txt`. OCR: 78 words / 432 chars / 12 boxes, mean 0.958. The page's ruling lines
are drawn graphics, not text — the check that would benefit from them is `t04_structure`, and it too
abstains because `src_lines` is 0. *Closes with* OCR on the path.

**hand-note-stamp-04 — (a), with a partial-OCR caveat inside it.** A receipt note ("Received from Shri
Anil Kulkarni the sum of Rupees Twenty Five Thousand only in cash…") with a red circular PAID stamp
over it. 0 source chars; 0-byte `.txt`. OCR: 49 words / 272 chars / 9 boxes, mean 0.977 — the lowest
char count of the eight, because it misses the first body line ("Received from Shri Anil Kulkarni the
sum of", lost to the stamp overlap) and the two curved ring lines ("GANESH PROVISION STORES", "NASHIK
ROAD"), i.e. roughly 9 of 12 visible text lines. This is a limitation of *this* OCR pass on overlapping
red stamp ink, not evidence that the page has no text: 7 body lines and the stamp's date line are
recovered verbatim. *Closes with* OCR plus a second pass on the stamp region.

**scan-form-clean-05 — (a).** A flat-bed scan of a printed "Goods Receipt cum Inspection Form" with a
6×4 table (Item code MS-4410, Qty received 240, Date of receipt 28/11/2026, Inspector S. More, PO
26/0917, Invoice INV-2288), checkbox row and two signatures. 0 source chars; 0-byte `.txt`. OCR: 72
words / 645 chars / 40 boxes, mean 0.980 — the highest confidence of the eight, and it returns the
table cell by cell, which is what `t04_structure` and `t13_amount_columns` would need. Word spacing is
lost in the header (`ANNAPURNAPOLYMERSPVT.LTD.`), so a post-OCR space-repair step belongs in whatever
fixes this. *Closes with* OCR on the path.

**scan-form-shadow-06 — (a).** The same form photographed with a shadow across the left edge and a
slight perspective tilt. 0 source chars; 0-byte `.txt`. OCR: 87 words / 658 chars / 40 boxes, mean
0.965 — more words than the clean twin, because the shadow did not stop it. This document is also
graded **`clean`, problem `none`** in `benchmarks/RANKING.csv`, which is the second half of the
problem: the shadowed scan reads as a perfect document on one half of the tool and as an unmeasured
one on the other, and neither half has read a word of it. *Closes with* OCR on the path, and a
re-grade once the numbers are real.

**scan-receipt-07 — (a).** A thermal-paper chemist bill photographed on a plain background: header,
four line items, Sub Total Rs 411.50, GST 12%, TOTAL Rs 461.00, UPI transaction number. 0 source
chars; 0-byte `.txt`. OCR: 55 words / 340 chars / 28 boxes, mean 0.953. Note that this is the one
document where a `.txt` full of text still does not make the check apply (§6): `t07_symbol_counts` is
the only check whose flag is `bool(s_cnt) or bool(t_cnt)`, so it fired — and failed — on a `.txt` the
source never drew, while the other eleven stayed at 0. That is a useful falsification: the abstention
is genuinely source-driven, not a blanket "no text ⇒ skip everything". *Closes with* OCR on the source
side, not the `.txt` side.

**scan-tilted-08 — (a).** A printed dealership certificate photographed at a visible rotation, text
legible throughout ("This is to certify that M/s Vidya Book Depot, Shop No. 4, Laxmi Road, Pune 411
030, is our authorised dealer…"). 0 source chars; 0-byte `.txt`. OCR: 41 words / 647 chars / 18
boxes, mean 0.973 — fewest words but third-highest char count, because its lines are long. Also graded
`clean` / `none` in `RANKING.csv`. The tilt costs `t02_position` nothing, since OCR boxes carry x.
*Closes with* OCR on the path.

---

## 6. What "closes it" actually means — measured, not asserted

I tested the remedy `pending.py` prescribes ("OCR, then re-measure") in both directions.

**(i) OCR text written into the `.txt`, source untouched → still 0/12.** For seven of the eight,
`verify_txt.py <original image-only pdf> <ocr.txt>` prints `0/12 applicable … NOT MEASURED`. The OCR
text is in the file and the instrument still cannot see it, because `src_text`, `_src_pages()` and
`_src_runs()` all read the *PDF*. (scan-receipt-07 is the exception above: 1/12, `t07` only.)
**Writing OCR into the `.txt` alone fixes nothing.**

**(ii) OCR text on the source side → 6–8 of 12 apply.** I built a counterfactual source for each
document: the original image plus invisible (`render_mode=3`) text at the OCR box coordinates, then
re-ran the verifier against the OCR `.txt`:

| document | counterfactual source chars | applicable | passed | failed |
|---|---|---|---|---|
| hand-note-mixed-03 | 499 | 6/12 | 5 | t02_position |
| hand-note-plain-02 | 412 | 6/12 | 4 | t02_position, t12_word_invention |
| hand-note-ruled-01 | 433 | 6/12 | 5 | t02_position |
| hand-note-stamp-04 | 273 | 6/12 | 5 | t02_position |
| scan-form-clean-05 | 646 | 6/12 | 5 | t02_position |
| scan-form-shadow-06 | 659 | 6/12 | 5 | t02_position |
| scan-receipt-07 | 341 | 8/12 | 3 | t01, t02, t03, t07, t12 |
| scan-tilted-08 | 604 | 6/12 | 4 | t02_position, t12_word_invention |

Read the **applicable** column only. The FAILs are artefacts of my synthetic layer — I placed each
line's text at its OCR box with the box height as the font size, so the x and pitch are approximations
and `t02_position` fails by construction; that is not a statement about the engine. The point is the
denominator: the same `.txt`, the same verifier, 0 → 6–8 applicable checks, purely from putting text
on the source side.

So the fix has two independent halves, and either alone leaves these eight unmeasured:

1. **Engine:** OCR the page image on the p2w path and emit the result as the page's text — the app
   already ships OCR (`OcrActivity`), it is just not wired into `PdfToWord`/`TxtWriter`. Failing that,
   emit a single marker line for a page whose only content is an image, so the `.txt` is not 0 bytes
   and `t10_page_completeness` has something to hold onto.
2. **Verifier:** give `verify_txt.py` a source-side OCR fallback, or run the measurement against
   OCR'd sources. Without this, a correct `.txt` scores 0 applicable — which is precisely what
   happened in test (i).

Until both land, the honest label is what `verify_txt.py` already prints, `NOT MEASURED` — not `PASS`.
`pending.py`'s "unmeasured" wording is right; its stated *cause* ("a scanned page has no text layer"
implying no text) is what this report corrects.

## 7. A symmetry worth flagging (out of scope, but the same defect)

The same vacuity still reads as a pass on the `.docx` half. In `benchmarks/RANKING.csv` all eight show
`text_recall=100.0, chars_missing=0`, and three of them — `hand-note-mixed-03`, `scan-form-shadow-06`,
`scan-tilted-08` — are graded `clean`, problem `none`. `text_recall` compares the rendered `.docx`'s
text with the source's (`report.py:1344`), and `04_chars_missing` is `s_chars - g_char_count`
(`verify_google.py:5286`), so 0 minus 0 passes. The archived `benchmarks/gverify/*.json` for these
documents show `41/41 passed` with `runs_matched: 0` — forty-one checks, no text compared. The `.txt`
half earned its `NOT MEASURED` verdict on 05 Dec; the `.docx` half has not yet.

## 8. Method and limits

- Text layer: PyMuPDF 1.28.6, `page.get_text()` per page, plus `page.get_fonts(full=True)` (0 fonts in
  all eight) and `page.get_images(full=True)` (1 full-page image in all eight).
- OCR: **RapidOCR (onnxruntime 1.32.0)**, PP-OCR models, on `page.get_pixmap(dpi=300)` renders.
  `tesseract` and `ocrmypdf` are not present in this sandbox and cannot be installed (no root, no
  `apt`); `pytesseract` is a wrapper with no engine behind it. RapidOCR is a different engine from the
  one named in the brief — its word counts should be read as a floor on what is recoverable, not as
  tesseract's numbers. Every box it returned scored ≥ 0.8, so the disagreement is small.
- I did not modify, commit or push anything; `git status` on the clone was clean at the start and end.
  The counterfactual PDFs and OCR text live outside the repo.
- **Not directly observed:** the engine's `.txt` bytes. There is no JVM in this sandbox and no
  committed `restxt/` output, so "0 chars" is derived from `TxtWriter.java:152` + the `12/12 abstained`
  row + `pending.py`'s docstring, not from reading the file. If a future run changes `TxtWriter` to
  write something for a picture block, this column must be re-measured.
- Not measured: what the `.docx` actually contains for these eight (image or not). The image block does
  reach `page.blocks` and `DocxWriter` writes `word/media/imageN.png`, but I could not build a `.docx`
  to confirm the page renders faithfully.
