# OCR sidecar build defect — diagnosis

Repo: kavopdf/app @ 343b560 (depth-1 clone, read-only). Corpus fetched with
`tools/p2w-bench/corpus-fetch.sh` → 244 PDFs, 0 missing. Engine fingerprint of the tree,
computed by `corpus-convert.engine_now()`: `52aee07e3fb0f26f`.

1. **The call path on `--ensure` is: main → ensure → build → convert_shard.** `--ensure` is
   dispatched at `corpus-convert.py:1290-1291` to `ensure()` (`:1202`), which calls `build()`
   (`:1007`); `build()` hands batches of PDFs to `convert_shard()` through a process pool
   (`corpus-convert.py:1070-1071`). `convert_one()` is NOT on this path — the corpus never
   calls it, which is the defect the file's own comments at `:383-389` and `:440-441` record.

2. **`ocr-sidecar.py` IS invoked on the corpus path, at `corpus-convert.py:971`.** Inside
   `convert_shard()`'s per-document loop the shard symlinks the PDF (`:952`), then
   `ensure_sidecar(src, quiet=True)` (`:971`), then symlinks `<name>.ocr.json` into the shard
   if it exists (`:972-974`). The function it calls is `ensure_sidecar()` (`:380`), which loads
   `ocr-sidecar.py` by path (`:400-402`) and calls `has_text_layer()` (`:403`) and
   `ocr_pdf()` (`:405`). So the "committed but never called" finding in FINDINGS/ and
   BLOCKERS.md:28 is closed; the code is wired.

3. **It produces nothing because a Python dependency it needs is not installed on a cold pod.**
   `ocr-sidecar.py:52` does `import tesserocr` *inside* `_tess_text()`, and that import sits
   outside the `try` at `:57`, so it raises instead of degrading. Measured here on the fetched
   corpus with the module absent: `ModuleNotFoundError: No module named 'tesserocr'`, thrown
   from `ocr_pdf()` → `_tess_text()` (`ocr-sidecar.py:110` → `:52`). `ensure_sidecar()` catches
   it at `corpus-convert.py:409` and returns False.

4. **The failure is then silenced by the caller.** `ensure_sidecar(src, quiet=True)`
   (`corpus-convert.py:971`) suppresses the only message that would name the cause
   (`:411-413`, guarded by `if not quiet`). Nothing is printed, no sidecar is written, and
   `if os.path.exists(_side)` at `:973` is False, so no sidecar is symlinked into the shard.

5. **With no sidecar in the shard, the engine writes an empty body by design.**
   `ConvertAll.sidecarHook()` returns `null` when `<name>.ocr.json` is absent
   (`tools/engine-verify/ConvertAll.java:39-41`), and conversion runs
   `PdfToWord.convert(in, "", sidecarHook(in))` (`ConvertAll.java:144`). A `null` hook means
   the page image is carried with no text layer — hence eight documents sharing one
   `word/document.xml` (`2578c1fe…`) and a 0-byte `.txt`. That shared hash is the signature of
   *nothing being written*, not of eight documents that happen to look alike.

6. **Why the dependency is missing: nothing on the `--ensure` path provisions it.**
   `pod-prep.sh:262-274` is the only place that does `pip install tesserocr`, fetches
   `eng.traineddata` into `/scratch/work/tessdata` and runs `ocr-sidecar.py` over the corpus —
   but `pod-prep.sh` is never called from `corpus-convert.py` (only the manual procedure in
   `FINDINGS/t08-gate-01-…-28NOV.sh:45` calls it). `tools/p2w-bench/requirements.txt` lists
   numpy, scipy, pymupdf and python-docx only — tesserocr is not a declared dependency.

7. **A second, quieter trap sits behind the first.** With tesserocr installed but
   `TESSDATA_PREFIX` unset, `tesserocr.image_to_text` raises
   `RuntimeError: … possibly an invalid tessdata path: ./`, and `_tess_text()` swallows it
   (`ocr-sidecar.py:57-60` returns `""`). Measured here: 0 characters returned, no exception
   surfaced. `ocr_pdf()` then writes a sidecar whose pages are all empty strings
   (`ocr-sidecar.py:108-113`, `:121`), `ConvertAll.java:96` maps empty text back to `null`, and
   the document still converts empty — but now `ensure_sidecar()` returns True, so even the
   non-quiet message would never fire. Provisioning the model is as necessary as the wheel.

8. **The eight PDFs are genuinely image-only — the empty docx is not a false alarm.**
   Measured with PyMuPDF on `/scratch/work/p2w/corpus`, all 1 page, 1 embedded image, 0 text
   characters on the page: `hand-note-mixed-03` 0 chars / 1 page, `hand-note-plain-02` 0/1,
   `hand-note-ruled-01` 0/1, `hand-note-stamp-04` 0/1, `scan-form-clean-05` 0/1,
   `scan-form-shadow-06` 0/1, `scan-receipt-07` 0/1, `scan-tilted-08` 0/1. None of them carries
   a text layer, so no other cause can explain the empty body for these eight.

9. **The mechanism is proven end-to-end at the Python boundary.** After
   `pip install tesserocr` (tesseract 5.5.4, leptonica-1.87.0) and fetching tessdata_best
   (15,400,601 bytes), `ensure_sidecar()` returns True for all eight and writes sidecars of
   533, 510, 437, 225, 710, 471, 362 and 740 characters respectively (19.9 s for the eight).
   The engine side of that path is already implemented (`ConvertAll.java:39-99`), so the only
   missing input is the sidecar file.

10. **`very-long-single-column-table` has a different cause — it is not an OCR case at all.**
    Measured with PyMuPDF: 3 pages, 0 images, 5109 characters of real text (1771 / 1828 / 1510
    per page), so `ensure_sidecar()` returns at `corpus-convert.py:403-404` without touching
    OCR. Its store record `benchmarks/gverify/very-long-single-column-table.json` reads
    `pages 3 / want 3`, `passed 45 of 47`, failing `18_displacement` and `44_header_footer`,
    with `docxml 2dde22b3…`; the committed manifest `benchmarks/DOCX-HASHES.json` (written
    2026-12-21T02:32 on the same engine `52aee07e…`) records its body as `1ac641e8…` and lists
    it as the single entry in `changed`. So its body moved on this engine — a table
    reflow/displacement problem on a 99-line single-column table, not a missing sidecar.

11. **Cross-check that confirms the diagnosis rather than the symptom.** The eight scans'
    store records were made on the tree engine (`52aee07e3fb0f26f`, 2026-12-20T23:00) and carry
    eight *different* body hashes (`db61d661…`, `09a2fb8a…`, `0e954de4…`, `480b08dc…`,
    `f8027066…`, `4034ac02…`, `e26bc2a7…`, `0d8411c1…`) at 41/47 passing. Those bytes were
    produced by a run that had sidecars. A cold `--ensure` reproduces none of them, which is
    exactly the reported symptom.

THE ONE-LINE FIX: in `build()` at `corpus-convert.py:1056` (immediately before the shards are
built, after `t0 = time.time()`), provision the OCR input the way `pod-prep.sh:262-274` already
does — one line that runs `pip install -q tesserocr`, ensures
`/scratch/work/tessdata/eng.traineddata` exists and exports `TESSDATA_PREFIX` — because
`ensure_sidecar()` at `:971` is already wired and fails only on the missing module
(`ocr-sidecar.py:52`) and the missing model; and pass `quiet` through at `:971`
(`ensure_sidecar(src, quiet=quiet)`) so a future failure names itself instead of vanishing.
