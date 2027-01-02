# The 8 scan documents: on THIS pod the built .docx DOES carry its OCR text (336-494 chars) - the silence is the source, not the build (sub-agent 02 Jan)

Sub-agent `scan8-ocr-why-zero`, 02 Jan 2027.

Correction measured on the fixer's pod after the sub-agent returned: `import tesserocr` works,
`/scratch/work/tessdata/eng.traineddata` exists, and every one of the 8 has an `.ocr.json` sidecar
in `/scratch/work/p2w/corpus`. The built `/scratch/work/p2w/out/<name>.docx` carries text:

    scan-receipt-07      14 <w:t> runs, 336 chars   docxml e26bc2a776e4
    hand-note-plain-02    9 <w:t> runs, 494 chars   docxml 09a2fb8a1562
    scan-form-shadow-06   6 <w:t> runs, 461 chars

So the 41/41 by silence is NOT a missing OCR sidecar: the SOURCE PDF has no text layer, so the
verifier's `s_runs` is empty whatever the .docx carries. `grep -c '<w:t ' out/<name>.docx` is the
number to check before blaming the build.

---

# Why the 8 image-only scans build to ZERO characters (and the one change that fixes it)

Read-only investigation, tree `kavopdf/app` @ `2ce026c8b226` (2 Jan 2027). No repo change made.

## 1. The gate: a file on disk, not a flag or an env var

There is no CLI flag and no env var in `corpus-convert.py` that switches OCR on. The gate is the
existence of the sidecar `<name>.ocr.json` beside the PDF, which the corpus path now writes itself:

    corpus-convert.py:1206   ensure_sidecar(src, quiet=True)        # inside convert_shard()
    corpus-convert.py:395-396  side = os.path.splitext(src)[0] + ".ocr.json"
                               if os.path.exists(side): return True
    corpus-convert.py:404-405  _mod = ... ocr-sidecar.py
                               pages = _mod.ocr_pdf(src)
    ocr-sidecar.py:52          import tesserocr
    ocr-sidecar.py:58          return tesserocr.image_to_text(Image.open(png), **kw)
    ocr-sidecar.py:161         "... 0 with text - NO sidecar written (tesseract read nothing: is tessdata present?)"

So the sidecar is written only if `tesserocr` imports AND a tessdata directory holding
`eng.traineddata` is reachable (`TESSDATA_PREFIX`, set by `pod-prep.sh:261,271` to
`/scratch/work/tessdata`). If either is missing, `ensure_sidecar` raises, is caught, returns False,
no sidecar is written, nothing is symlinked into the shard, `ConvertAll` gets no OcrHook and emits the
page image only. The 17DEC finding's 517-718-character build is what this same code produces when
that gate is open; the 0-character build is what it produces when the gate is shut. Both are "the
tree's code" — the difference is the pod, not the source.

## 2. What is missing on THIS pod

* `python3 -c "import tesserocr"` -> `ModuleNotFoundError: No module named 'tesserocr'`.
* `/scratch/work/tessdata` does NOT exist (the brief said it did); `TESSDATA_PREFIX` is unset.
* `/scratch/work/p2w` does not exist at all, so there is no corpus and no `/scratch/work/p2w/out/`
  — the `.docx` the brief points at was never built here. `sh-ws/*.pdf` and `sh-ws/*.ocr.json` in the
  clone are dangling symlinks to `/scratch/work/p2w/corpus`.
* No `.ocr.json` and no scan PDF exists anywhere in the clone, so the sidecar logic could not be run
  read-only here.

## 3. Measured character counts (the tree's own committed artifacts)

`tools/engine-verify/--help/<name>.docx`, all 8: `word/document.xml` = **1914 bytes**, **0** `<w:t>`
runs, **0** characters, 1 `<w:drawing>`, `.txt` = 0 bytes. Seven of the eight share
`sha256(document.xml)[:12] = 2578c1fe0dd6` — the exact shared empty-body hash quoted at
`corpus-convert.py:1002` ("word/document.xml 1914 bytes, seven of them one shared hash
2578c1fe0dd6..."). `out-ocr/hand-note-mixed-03.docx` (despite the directory name) is the same
0-character build: 1914 bytes, 0 chars, hash `2578c1fe0dd6`. `scan-form-shadow-06` differs from the
others by 1830 EMU in picture extent only (`cx 7560259` vs `7562088`), still 0 characters.

What the OCR build is said to carry: the 17DEC finding says **517-718 characters**; the 17DEC relay
finding's per-document table reads 519 / 496 / 429 / 221 / 677 / 463 / 338 / 720, i.e. a range of
221-720, so "517-718" describes only the upper five of the eight. Not re-measurable on this pod.

## 4. The skip is silent

`convert_shard()` calls `ensure_sidecar(src, quiet=True)` (line 1206). `ensure_sidecar`'s own
"no OCR sidecar for X ... - this document converts WITHOUT its text" print sits behind
`if not quiet:` (line 411), so on the corpus path it never prints. Worse, the 0-character result is
then accepted as a good conversion: `_docx_ok` returns True for a 0-byte `.txt` when the `.docx`
carries `word/media/` (line ~986), and the document gets a cache key. `pdf_sig` folds the sidecar's
bytes in (line 1017), so an empty build stays "fresh" for the life of the engine until a sidecar
exists.

## 5. Recommendation — one sentence

No code change is needed: `python3 -m pip install tesserocr`, put `eng.traineddata` (tessdata_best)
at `/scratch/work/tessdata` with `TESSDATA_PREFIX` set, then rebuild the eight — the sidecar appearing
changes `pdf_sig`, so the cache key misses and those eight (and only those) re-convert with their OCR
text; the only code tweak worth making is dropping `quiet=True` at line 1206 so the failure is named.
