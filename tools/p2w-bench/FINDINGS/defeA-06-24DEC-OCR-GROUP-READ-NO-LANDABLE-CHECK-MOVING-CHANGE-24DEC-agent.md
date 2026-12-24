# `defect-group-big:ocr` — what is left to try (read-only answer)

Repo cloned at `1f87a9f` (`git clone --depth 1 https://github.com/kavopdf/app`), engine in tree
`f909929be1cbc03c`. Nothing was changed, no engine was run, no conversion was made.

## Verdict

**No check-moving, landable change is left in this group.** The group's own documents pass every
check today; the row is in `pending.py` because of a bookkeeping false positive. The one genuinely
unlanded item among the 29 files is an OCR *provisioning* gap on the `corpus-convert.py` path, which
moves no check.

### Why the group is really closed

* `benchmarks/gverify/*.json` (engine `f909929be1cbc03c`, 23 Dec 20:57–21:01): all eight image-only
  scans `41/41`, `failed: []` —
  `hand-note-mixed-03` `db61d661…`, `hand-note-plain-02` `09a2fb8a…`, `hand-note-ruled-01`
  `0e954de4…`, `hand-note-stamp-04` `480b08dc…`, `scan-form-clean-05` `f8027066…`,
  `scan-form-shadow-06` `4034ac02…`, `scan-receipt-07` `e26bc2a7…`, `scan-tilted-08` `0d8411c1…`.
* `tools/p2w-bench/txt/RANKING-TXT.csv`: all eight `failed_ids = -` (3/3, 5/5, 3/3, 3/3, 5/5, 5/5,
  5/5, 5/5). No document of the 244 has `applicable = 0` any more.
* `pending.py` (156 rows) has no row for any of the eight. The only scanned-document row is
  `open:15_stamp_on_scanned_page`, which has a text layer (21 chars) and never reaches OCR.
* `tools/p2w-bench/ATTEMPTS.json` → `ocr-vanish-hidden` is `LANDED`; `defect-group-big:ocr` has 1 of
  10 attempts, `defect-group-closed:ocr` is skipped.

### Why `pending.py` says the store refutes it (the 14 documents)

`findings-group.py::closed_is_measured()` matches document names and check ids as plain tokens. The
ids it matched — `04_chars_missing`, `05_chars_extra`, `13_text_colours`, `18_displacement`,
`44_header_footer`, `59_shape_anchor`, `t01_word_accuracy`, `t03_symbols`, `t07_symbol_counts`,
`t12_word_invention` — appear in the group's files as the scans' *pre-fix* state
(`20DEC-…-DRAWN-ON-TOP-…`: "38/41 … failing 05_chars_extra (source 0, render 569), 13_text_colours,
28_clipped_at_edge") and as neighbouring defects, not as claims about these documents:

    041122-Account_Opening_Form            04,05,18,44,59        Account_Opening_Form_Fillable_filled  04,05,18,44,59
    05_round_company_seal_curved_text      04,13,59              15_stamp_on_scanned_page              04,13,44,59
    330_cad_drawing_sheet                  04,18,59              350_question_paper                    18
    391_survey_questionnaire_grid          18,59                 401_trifold_brochure                  04,18,59
    416_many_tiny_pages                    18,44                 60_page_border                        04
    Prakashan_Print_Fidelity_Handbook      04,05,18,44,59,t01,t03,t07,t12
    itr-computation-with-slab-table        18                    table-across-page-break-repeated-header 18,44,59
    very-long-single-column-table          18,44

Only nine documents in the 244 are scanned (`SCANNED-DOCX-PROBLEM-LOG-05DEC-agent.md`): the eight
image-only scans plus `15_stamp_on_scanned_page`, "the one document of the nine that HAS a text layer
(21 characters)". `ensure_sidecar()` (`corpus-convert.py:380-404`) returns before OCR when
`has_text_layer()` is true, so no OCR change can move any of the 14. `DOCX-8-REFUSED-ARE-PAGE-COUNT-NOT-OCR-05DEC-agent.md`
proves the same for the eight `page_count_refused` documents: zero overlap with the scans, all have a
text layer, "fixing OCR cannot move their page count".

## 1. The one unlanded change I would try

Provision the OCR input on the path the fixer's build takes. Three edits, one defect:

* `tools/p2w-bench/corpus-convert.py`, `build()` (line 1101): insert immediately after
  `t0 = time.time()` (line 1148) and **before** the shard work list is built (lines 1156–1160) the
  three commands `pod-prep.sh:261-274` already runs — `pip install -q tesserocr`, fetch
  `/scratch/work/tessdata/eng.traineddata` if missing, `os.environ["TESSDATA_PREFIX"]=…`.
* same file, `convert_shard()` line 1063: `ensure_sidecar(src, quiet=True)` →
  `ensure_sidecar(src, quiet=quiet)`, which needs `quiet` added to the `work` tuple built at line
  1160 and to `convert_shard`'s `srcs, out, cp, java` unpack at line 1043. Today the only message
  that names the cause is guarded by `if not quiet` in `ensure_sidecar` (380-413) and the caller
  silences it.
* `tools/p2w-bench/ocr-sidecar.py:52`: `import tesserocr` sits **outside** the `try` at line 57, so
  it raises instead of degrading; move it inside and `return ""`.
* `tools/p2w-bench/requirements.txt` lists numpy, scipy, pymupdf, python-docx only — add
  `tesserocr>=2.13`.

Diagnosis and the measured mechanism are in
`tools/p2w-bench/FINDINGS/21DEC-THE-SCANS-BUILD-EMPTY-BECAUSE-TESSEROCR-IS-NOT-PROVISIONED-21DEC-agentB.md`
(its line numbers, `build():1056` and `:971`, are stale; today 1148 and 1063). `pod-prep.sh` is not
called from `corpus-convert.py`, so a cold pod on `corpus-convert.py --ensure/--force` writes no
sidecar, `ConvertAll.sidecarHook()` returns null, and the eight scans come out with one shared empty
body `2578c1fe…` and a 0-byte `.txt`.

**The engine idea that is also unlanded, and that I would NOT spend the attempt on:** the hidden OCR
transcript still occupies flow (`PdfToWord.readPage`, `p.hidden = true` at `PdfToWord.java:1056` and
`:1085`, `p.top = 0`, an 11 pt run; `DocxWriter.flowParagraph` at `DocxWriter.java:7640` →
`runXml(..., hidden)` at 7655-7657, `<w:vanish/>` at 7792). `20DEC-6179D975B-…` names the cost as
+0.06…+0.35 share5 on four scans. That is exactly the instrument's repeatability band, and
`22DEC-PENDING-REGRESSION-FIRST8-VERDICT-22DEC-agent.md` records commit `ae5659db0` printing the same
four rises on **byte-identical** `.docx`; the four values are also already committed in
`benchmarks/RANKING.csv` (14.23 / 1.39 / 0.90 / 0.23), so no row is pending for them.

## 2. The document that would prove it

`scan-form-clean-05` (any of the eight would do; it is the one whose store record carries the whole
signature). Today, engine `f909929be1cbc03c`: `41/41` Google, `41/41` LibreOffice, `docxml
f8027066d7764c009a9053127cecc28cb5cffa67cdfd498dfaec6435cd2ea82b`, `.txt` `5/5`, `failed_ids = -`.

**No check id fails today on it, and none can be made to fail by this change** — the settlement is a
character count, not a check:

* cold pod, `corpus-convert.py --ensure`, after the change: `<name>.ocr.json` exists beside the PDF,
  the `.docx` body hash is `f8027066…` again, the `.txt` is non-empty;
* cold pod, today: no sidecar, body hash `2578c1fe0dd6…` (the shared empty hash named in
  `tools/p2w-bench/REPORT-17DEC-FIXER.md:57`), 0-byte `.txt`, and `RANKING-TXT.csv` would show
  `applicable = 0` for all eight — which `gverify` **cannot** see, because an empty `.docx` against a
  page with no text layer scores 41/41 (`17DEC-…-THE-TWO-INSTRUMENTS-DISAGREE-17DEC-fixer.md`).

## 3. Angles already refuted (do not repeat)

* `FINDINGS/OCR-8-DOC-DECISION-150-STRIP-CANNOT-BE-ADOPTED-05DEC-agent.md` — 150-dpi three-strip
  tiling: `scan-tilted-08` 49 words → 9; forbidden by the no-deletion rule.
* `FINDINGS/OCR-TILING-IS-NOT-A-CLEAN-WIN-05DEC-agent.md` — same, at word level (62 → 34 distinct words).
* `FINDINGS/OCR-FOOTER-LOSS-IS-THE-DPI-AND-THE-FIX-IS-PROVEN-05DEC-agent.md` — footer loss was 120 dpi, fixed at 150.
* `FINDINGS/OCR-VISUAL-VERIFICATION-FOOTER-LOST-05DEC-agent.md` — the rapidocr-era footer loss (superseded).
* `FINDINGS/OCR-FINAL-STATE-TWO-ITEMS-OPEN-05DEC-agent.md` — the two remaining character items, with
  every lever tested: `Phase Il` vs `Phase II` (200 dpi right, 300/600 wrong — a coin flip) and the
  signature squiggle; confidence filter **rejected** (93 confidences vs 91 words; the GSTIN
  `27ABLFS4821K1Z9` scores 36).
* `FINDINGS/OCR-APP-IS-MLKIT-ANDROID-ONLY-05DEC-agent.md` — the app's OCR is ML Kit, Android-only;
  a desktop OCR number is not the app's number.
* `FINDINGS/OCR-TESSERACT-BEATS-RAPIDOCR-MEASURED-05DEC-agent.md`,
  `FINDINGS/OCR-TESSERACT-IS-ALSO-FASTER-MEASURED-05DEC-agent.md`,
  `FINDINGS/OCR-TESSDATA-BEST-SWITCHED-05DEC-agent.md`,
  `FINDINGS/OCR-SWITCHED-TO-TESSERACT-VERIFIED-05DEC-agent.md`,
  `FINDINGS/OCR-ACCURACY-MEASURED-05DEC-agent.md` — engine and model choice settled (Tesseract +
  tessdata_best; 2.8x faster).
* `FINDINGS/OCR-ZERO-JOINED-WORDS-ACHIEVED-05DEC-agent.md` — joined words closed: 722 words, 0 joined.
* `FINDINGS/OCR-SIDECAR-FORMAT-COMPATIBLE-VERIFIED-05DEC-agent.md`,
  `FINDINGS/OCR-END-TO-END-VERIFIED-FOOTER-IN-TXT-05DEC-agent.md`,
  `FINDINGS/OCR-POD-PREP-WIRED-FOR-TESSERACT-05DEC-agent.md`,
  `FINDINGS/TXT-ALL-244-HAVE-TXT-OCR-FIXED-05DEC-agent.md` — the sidecar contract and the .txt path.
* `FINDINGS/TXT-A-01-SCAN-8-ARE-ENGINE-DEFECTS-05DEC-fixer.md` — `applicable` is computed from the
  **source PDF**, so writing OCR text into the `.txt` alone leaves `applicable = 0`.
* `FINDINGS/DOCX-8-REFUSED-ARE-PAGE-COUNT-NOT-OCR-05DEC-agent.md` — the eight `page_count_refused`
  documents are a layout/page-count defect with zero overlap with the scans.
* `FINDINGS/OCR-KABHI-NAPA-HI-NAHI-GAYA-03DEC-agent.md` — OCR was never measured at all before 05 Dec.
* `FINDINGS/SCANS-DOCX-MADE-BUT-THREE-ARE-GARBAGE-05DEC-agent.md`,
  `FINDINGS/SCANNED-DOCX-TEXT-AND-IMAGE-COLLIDE-05DEC-agent.md`,
  `FINDINGS/SCANNED-DOCX-PROBLEM-LOG-05DEC-agent.md` — the text-over-image collision and the per-document log.
* `FINDINGS/20DEC-THE-SCANS-OCR-TRANSCRIPT-WAS-DRAWN-ON-TOP-OF-THE-SCAN-EIGHT-DOCUMENTS-CLEAN-20DEC-fixer.md`
  — the `w:vanish` change that **landed** (eight documents 41/41).
* `FINDINGS/20DEC-6179D975B-IS-THE-SCAN-REGRESSION-AND-MEASURE1-CANNOT-SEE-IT-fixer.md` — the vanish
  layout cost, plus the `measure1.py` sidecar false negative (that instrument fix **has** landed:
  `tools/p2w-bench/measure1.py:57-62` now symlinks the sidecar).
* `FINDINGS/20DEC-ROW-ONE-IS-A-RECORDED-TRADE-AND-FOUR-SCANS-REFUSE-THE-TABLE-fixer.md` — the gate
  refusal on the four scans; the table now carries the four values.
* `FINDINGS/17DEC-THE-EIGHT-SCANS-NOW-CARRY-THEIR-OCR-AND-THE-TWO-INSTRUMENTS-DISAGREE-17DEC-fixer.md`,
  `FINDINGS/17DEC-THE-OCR-GAP-CLOSED-IN-THREE-COMMANDS-17DEC-relay.md` — the pre-vanish 38/41 state.
* `FINDINGS/09DEC-OCR-TEXT-IN-SCAN-DOCX-AND-FOUR-ROWS-THAT-DO-NOT-REPRODUCE-fixer.md` — four rows that never reproduced.
* `tools/p2w-bench/FINDINGS/22DEC-PENDING-REGRESSION-FIRST8-VERDICT-22DEC-agent.md` — the 0.06–0.35
  repeatability band; the four scan rises occur on identical bytes.

## 4. Confidence

**High (~85%)** that no check-moving change is left: every check id in the group's stores is green on
all eight scans, in both renderers and in `.txt`, and the 14 documents `pending.py` cites are not
scanned documents.

**What would falsify it:** (a) a corpus PDF other than the nine named that has no text layer (which
would mean an unmeasured OCR document); (b) a Google render of one of the eight that fails a check
after the 23 Dec 21:00 store — the store was written on the tree engine, so a re-measure on a new
engine is the only thing that could reopen it; (c) a `share5` measurement of `scan-tilted-08` or
`scan-form-clean-05` outside the 0.06–0.35 band, which would make the `w:vanish` layout cost real and
worth the attempt; (d) `pod-prep.sh` being the only route any fixer build takes, which would make the
provisioning change in §1 unnecessary.
