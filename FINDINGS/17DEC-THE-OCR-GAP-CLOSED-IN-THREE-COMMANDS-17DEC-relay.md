# The OCR gap closed in three commands, and the blocker that said it could not be

**17 Dec 2026, relay slot. No engine change. `regress.py --check` PASS.**

## 0. The wrong claim, and where it came from

The first half of this run wrote a `BLOCKERS.md` row saying the eight image-only documents could not
be OCR'd on this pod because "`pip install tesserocr` needs system leptonica and cannot be built
here". That was **wrong**, and it was written from reasoning rather than from a measurement. A
sub-agent audited it and ran the install; this run then reproduced it.

    $ python3 -m pip install tesserocr
    $ python3 -c "import tesserocr; print(tesserocr.tesseract_version())"
    leptonica-1.87.0
      libjpeg 6b (libjpeg-turbo 1.5.3) : libpng 1.6.34 : libtiff 4.0.9 : zlib 1.2.11 : libwebp 1.0.0

The manylinux wheel carries libtesseract and leptonica inside it, so no apt and no root are needed -
which the repository already said in its own words at `tools/p2w-bench/pod-prep.sh:246`.

## 1. The three commands

    python3 -m pip install tesserocr
    curl -sSL -o /scratch/work/tessdata/eng.traineddata \
      https://github.com/tesseract-ocr/tessdata_best/raw/main/eng.traineddata     # 15,400,601 bytes
    TESSDATA_PREFIX=/scratch/work/tessdata python3 tools/p2w-bench/ocr-sidecar.py /scratch/work/p2w/corpus

Result, measured: **8 sidecars written in 6 s**, one per image-only document -
`hand-note-mixed-03`, `hand-note-plain-02`, `hand-note-ruled-01`, `hand-note-stamp-04`,
`scan-form-clean-05`, `scan-form-shadow-06`, `scan-receipt-07`, `scan-tilted-08`. The other 237 were
skipped because they have a text layer.

## 2. What the eight look like now

Re-converted through `convert_shard()` on engine `cc26032089ec6e51`:

| document | text chars before | after |
|---|---:|---:|
| hand-note-mixed-03 | 0 | 519 |
| hand-note-plain-02 | 0 | 496 |
| hand-note-ruled-01 | 0 | 429 |
| hand-note-stamp-04 | 0 | 221 |
| scan-form-clean-05 | 0 | 677 |
| scan-form-shadow-06 | 0 | 463 |
| scan-receipt-07 | 0 | 338 |
| scan-tilted-08 | 0 | 720 |

Google page counts, re-measured on the new bytes (release `p2w-ocr8-17dec`, unique name per
document): **all eight 1 -> 1, source 1, none refused, none worse.** `regress.py --check` PASS, and
`google-leg : all 244 results carry the engine in the tree`.

This is the first time these eight have been measurable at all. `ocr-sidecar.py`'s own docstring
records why it matters: all eight came out `applicable = 0` in `RANKING-TXT.csv`, so twelve `.txt`
checks abstained - "not the documents being clean and not them failing, but the harness refusing to
look."

## 3. What is still open, and it is two code edits, not a permission

**The corpus path never OCRs.** The sidecar step lives in `corpus-convert.py:convert_one()`
(`:393-418`), and `convert_one()` is not the path the corpus takes: the corpus calls
`convert_shard()` (`:710`, from `:836` and from `corpus-slice.py:315`), which only **symlinks** a
sidecar that already exists (`:739-741`). So on a cold pod nothing writes a sidecar and the shard has
nothing to symlink.

**And the failure is swallowed.** `corpus-convert.py:414-418`:

    except Exception:
        # A document that cannot be OCR'd still converts: ...
        pass

Two edits close it: run the sidecar step inside `convert_shard()` before the symlink loop, and replace
that `pass` with a named, non-fatal message so a pod without the model says so instead of producing an
image-only `.docx` in silence. Neither edit changes any byte the engine emits, so neither needs an
engine re-measure - but both are `.py`, and `regress.py` fingerprints only the engine `.java`.

## 4. What is queued

The eight store records still carry the `word/document.xml` hash of the image-only build, so
`gverify.py --report` queues exactly those eight for their 42-check leg. That leg belongs to the `:20
gverify` cron (up to 60 documents a run, about one run for eight), and it can now measure them,
because the bytes it will fetch carry text. This run did not take it: it is a different stage's work
and Stage A's numbers do not depend on it.
