# Stage D — the corpus cache key was the `.docx` SIZE, not its bytes, and a detected drift was never rebuilt

1 Jan 2027 · fixer slot 09:13 IST · Stage C is open (Google refused 0, LO refused 0, snapshot CLEAR)
· no engine change · **landed**, `tools/p2w-bench/corpus-convert.py`

## 1. The defect, in two halves

**Half one — the key is a number, and the number is a coincidence.**

    corpus-convert.py:491   write_key(name[:-4], engine_now(), pdf_sig(src), os.path.getsize(_docx))
    corpus-convert.py:1139  return write_key(stem, engine, sig, os.path.getsize(docx))
    corpus-convert.py:1216  write_key(name[:-4], eng, pdf_sig(src), os.path.getsize(docx))

all three writers stored `os.path.getsize(docx)`, an int, and `doc_fresh()` compares an int
against the size (`:1102-1104`). `_docx_sig()` — the sha256 over the zip entries, which is the
document — exists at `:1027` and its own docstring says why size is wrong: *"Size is a coincidence;
bytes are the document."* The hash branch at `:1105-1107` is dead in this tree because no writer
ever emits a hash.

**Reproduced on this pod** (two corpus documents that happen to share a byte count):

    02_stamp_rotated_15deg_upleft.docx  8418 bytes   _docx_sig 5fad11d1a239c852
    03_stamp_vertical_90deg.docx        8418 bytes   _docx_sig c971846503d6d7ac

`cp 03 02`, then `doc_fresh("02_stamp_rotated_15deg_upleft", ...)` → **True**, with the file now
holding a different document. The key was `{'docx': 8418}`.

**Half two — the drift `--ensure` detects is detected and then not repaired.**

    corpus-convert.py:1469  drift = _bodies_drift(st)
    corpus-convert.py:1470  if drift: print("rebuilding: ..."); return build(jobs, quiet, force=True)

`build()`'s todo (`:1283-1285`) is

    todo = [p for p in pdfs
            if (force and _txt_old(p)) or not doc_fresh(os.path.basename(p)[:-4], p, eng)]

On a warm pod the `.txt` files are newer than the newest engine source, so `_txt_old(p)` is False
for every document, and the drifted `.docx` still pass `doc_fresh()` (same engine, same size).
`force=True` therefore rebuilds **nothing**. The audit agent measured the whole path on
`041122-Account_Opening_Form` with a doctored same-size `.docx`: `--ensure` printed
"rebuilding: 1 of 244" and then "244 converted, nothing left to do", re-wrote the stamp from the
drifted file, and the next call printed "cache verified: 12 of 12 … corpus is warm".

`--ensure` is what `gverify.py --plan` calls (`:660`), and `gverify.py` reads the `docxml` hash
out of the cache (`_docxml_sha:283-296`, `_record_current:885-913`); `regress.py --check` reads
the same cache (`DOCX_OUT:1162`, `_docxml_sha:1168-1183`). A cache that can serve a document
this engine did not write is a number that does not describe the thing it is printed against —
the failure this pipeline names most often.

## 2. The change

* `_docx_key(path)` — `_docx_sig(path)`, falling back to the size only when the zip cannot be
  read, so a key is never written null. The three `write_key()` sites now store it.
* `build(..., rebuild=None)` — the names in `rebuild` are added to `todo`.
* the drift branch calls `build(jobs, quiet, force=True, rebuild=drift)`.

Old keys hold an int and stay valid (the int branch at `:1102` is kept, deliberately: a warm
cache written before this change must not pay a rebuild to satisfy a stricter test). Every key
written from now on holds the bytes.

## 3. Measured before and after

| | before the change | after |
|---|---|---|
| key written for a converted document | `"docx": 8418` | `"docx": "5fad11d1a239c852"` |
| `doc_fresh` with 03 copied over 02 (same size) | **True** | **False** |
| `doc_fresh` on the real file | True | True |
| `regress.py --check` | PASS | **PASS** (engine fingerprint 376c03b31b4cae7e, 0 documents moved) |

Nothing in the engine moved: no `.java` file is touched, so no `.docx` in the corpus changes and
the Google and LibreOffice stores stand. `selfcheck.py` after the commit: see §4.

## 4. Verification after the commit

`python3 tools/p2w-bench/selfcheck.py` — 223 tools, 0 do not start; `--save` writes the baseline
and exits 0.

## 5. What this does not do

It does not move the clean count. It removes a way for a measurement to be taken on a document
this engine did not write — which is the precondition for every attempt that follows.
