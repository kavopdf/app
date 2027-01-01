# Audit: can the converted-corpus cache serve a .docx that is not the engine's output?

**1 Jan 2027. Repository `kavopdf/app` @ `6d71088`, clone at `/scratch/work/CS`, read-only (repo left clean —
see §7). Engine built and all 244 documents converted on this pod to reproduce.**

## Verdict

**Real defect — but not for the reason the claim gives.** The claim's evidence (72 moved, 33 control,
"about 46 cached .docx") does not reproduce here and is almost certainly the known post-pass instrument
error. The *conclusion* is nevertheless true, and I reproduced it: the per-document freshness test compares
the cached .docx by **byte size**, never by content, and `--ensure`'s "rebuild" of a drifted document
converts nothing and re-stamps the drifted bytes.

Fix: **`write_key()` must record `_docx_sig(docx)` (the content hash) instead of `os.path.getsize(docx)`,
and `doc_fresh()`'s `isinstance(_stored, int)` size branch must be removed** — `corpus-convert.py:491`,
`:1139`, `:1216` write the size, `:1102-1104` trusts it.

---

## 1. How the cache decides a .docx is still valid

`corpus-convert.py:1073-1113` — `doc_fresh(stem, src, engine, sig)`:

```
1082:    k = read_key(stem)
1083:    if not k:
1084:        return False
1087:    if k.get("engine") != engine:
1088:        return False
1091:    if not sig or k.get("pdf") != sig:
1092:        return False
1093:    docx = os.path.join(CACHE, stem + ".docx")
1094:    if not _docx_ok(docx):
1095:        return False
1097:        _stored = k.get("docx")
1102:            if isinstance(_stored, int):
1103:                if _stored != os.path.getsize(docx):
1104:                    return False
```

The key is `/scratch/work/p2w/.keys/<stem>.json` = `{engine, pdf, docx, at}` (`write_key`, `:1060-1071`).

- **Engine fingerprint — YES.** `engine_sources("docx")` (`:248-287`): sha256 of `name+bytes` of every
  `app/src/main/java/com/kavopdf/app/engine/*.java` (minus `TxtWriter.java`, `DOCX_EXCLUDES` at `:245`)
  plus `_props_key()` (the `P2W_PROPS` layout flags). 16 hex chars. `doc_fresh:1087` compares it.
- **PDF hash — YES.** `pdf_sig()` (`:993-1022`): sha256 of the PDF bytes **plus** the `.ocr.json` sidecar
  if present, first 16 hex. `doc_fresh:1091` compares it.
- **The cached .docx's own bytes — NO.** The third field is a **size**. All three writers store
  `os.path.getsize(docx)`:
  - `:491` `write_key(name[:-4], engine_now(), pdf_sig(src), os.path.getsize(_docx))` (single-doc path)
  - `:1216` `write_key(name[:-4], eng, pdf_sig(src), os.path.getsize(docx))` (shard path)
  - `:1139` `return write_key(stem, engine, sig, os.path.getsize(docx))` (`adopt_legacy`)

  So the hash branch at `:1105-1107` (`_docx_sig`) is **dead in the current tree** — no key in the tree
  holds a hash. The comment at `:1099-1101` ("OLD KEYS HOLD A SIZE, NEW KEYS HOLD A HASH") describes a
  migration that never happened: the writers still emit the int.

`adopt_legacy` (`:1114-1139`) is weaker still: it writes a size-based key for any unkeyed .docx whose
mtime is newer than the progress file's timestamp (`:1132`) while the progress file names this engine.
Called from `corpus-slice.py:250`.

## 2. The path that serves an older engine's .docx

**Path A — the size test.** Any cached `.docx` replaced by a different document of the *same byte size*
(e.g. another engine's output that happens to compress to the same length) passes `doc_fresh`. Measured:
a same-size doctored document returns `doc_fresh -> True` and the slicer answers "already converted on
this engine - nothing to do, no stamp written". Reproduced end to end in §3.

**Path B — `--ensure` launders the drift instead of fixing it.** `ensure()` does detect it (`:1466-1470`):

```
1466:            drift = _bodies_drift(st)
1467:            if drift:
1468:                print("  rebuilding: %d of %d documents in the cache are not the bytes this cache "
1469:                      "recorded it wrote (%s)" % ...)
1470:                return build(jobs, quiet, force=True)
```

but `build()`'s todo is gated (`:1284-1285`):

```
1284:    todo = [p for p in pdfs
1285:            if (force and _txt_old(p)) or not doc_fresh(os.path.basename(p)[:-4], p, eng)]
```

`force=True` re-converts a document only if its **.txt is older than the newest engine source**
(`_txt_old`, `:1281-1283`). On a warm pod the .txt is newer, and `doc_fresh` is True — so the drifted
document is **not** in `todo`, `:1291 write_stamp(eng, len(pdfs))` runs, and `write_stamp` (`:306-339`)
re-reads `_body_hash` from the very files that drifted. The drifted bytes are then recorded as this
engine's output. Observed verbatim:

```
  rebuilding: 1 of 244 documents in the cache are not the bytes this cache recorded it wrote (041122-Account_Opening_Form)
  244 converted, nothing left to do - cached for engine 0bb317f05f7da4c8
```
```
  cache verified: 12 of 12 sampled documents are byte-identical to a fresh conversion
  corpus is warm: 244 documents, engine 0bb317f05f7da4c8 - nothing to rebuild
```

The doctored file was still in the cache at that point. The 12-document stride sample
(`VERIFY_SAMPLE`, `:1349`; `verify_sample`, `:1369-1441`) cannot catch 1 of 244.

Not a path: a partial conversion (`_docx_ok` at `:1094` rejects 0-byte/empty corpses), a missing key
(`:1083`), an engine move or a re-fetched PDF (`:1087`, `:1091`) — all correctly rebuild.

## 3. Reproduction (cheap, one document, `041122-Account_Opening_Form`)

```
# build a clean cache: 244 .docx on engine 0bb317f05f7da4c8
bash tools/p2w-bench/jdk-fetch.sh
bash tools/p2w-bench/corpus-fetch.sh
bash tools/p2w-bench/pod-prep.sh                    # 228 converted
python3 tools/p2w-bench/corpus-convert.py --ensure -j 4      # 244 converted, 0.1 min

# doctor the cached .docx: same length text change inside word/document.xml, same file size
#   engine output : 150520 bytes, document.xml 78d3dda16d64
#   doctored      : 150520 bytes, document.xml e958f03cbfaa
#   key docx field: 150520   (a size, not a hash)
#   doc_fresh -> True

python3 tools/p2w-bench/corpus-slice.py --only 041122-Account_Opening_Form --status
#   -> "to go : 0"
python3 tools/p2w-bench/corpus-slice.py --only 041122-Account_Opening_Form --budget 60 -j 1
#   -> "041122-Account_Opening_Form is already converted on this engine - nothing to do, no stamp written"
#   BEFORE slice: document.xml e958f03cbfaa   AFTER slice: e958f03cbfaa   <-- REUSED, not rebuilt

python3 tools/p2w-bench/corpus-convert.py --ensure -j 4
#   -> "rebuilding: 1 of 244 ... (041122-Account_Opening_Form)"
#   -> "244 converted, nothing left to do - cached for engine 0bb317f05f7da4c8"
#   stamp["bodies"]["041122-Account_Opening_Form"] = e958f03cbfaa   <-- the drift is now CERTIFIED
python3 tools/p2w-bench/corpus-convert.py --ensure -j 4
#   -> "cache verified: 12 of 12 ..." / "corpus is warm ... nothing to rebuild"
```

A size-changing doctor is rejected (the `:1103` comparison); the same-size one is served. The cache was
restored to the engine's own bytes afterwards; the repo was not touched.

## 4. Does a measurement tool publish a wrong number from this cache?

- **`gverify.py --report` / `collect()` — yes.** `_docxml_sha()` (`gverify.py:283-296`) hashes
  `OUT/<name>.docx`; `_record_current()` (`:885-913`) pairs that hash with the engine read from
  `/scratch/work/p2w/.stamp` (`_stamp_vs_tree`, `:846-880`). `--ensure` having re-stamped the drifted
  body under the tree's engine, the guard passes and the verdict is published as current for a document
  the tree does not emit. `gverify.py:1691-1725` already warns that a warm-but-wrong cache makes the
  printed refusal delta describe a document the tree no longer builds.
- **`gverify.py --plan` / `--plan --restamp` — yes.** `:660` runs `corpus-convert.py --ensure` itself;
  it gets "warm" and plans the restamp against the wrong bytes. `--restamp` does re-measure every
  document (`:626-630`), but it measures the cached .docx, not a fresh build.
- **`regress.py --check` — yes.** `DOCX_OUT` (`:1162`) and `_docxml_sha` (`:1168-1183`) read the cache;
  `_verdict_on_this_build` (`:1186`) accepts a stored verdict whose `docxml` equals the cache's, so a
  verdict recorded from the same wrong cache matches and the gate passes. `google_safe.py` reads the same
  directory (`regress.py:2523`).
- **`snapshot.py` — no.** No reference to `/scratch/work/p2w/out` (its `_NONWORK_CACHE` at `:206` is
  unrelated).

## 5. What the claim's own number is

Measured on this pod, engine `0bb317f05f7da4c8`, all 244 documents:

| comparison | documents differing (word/document.xml) |
|---|---|
| cache (corpus path) vs **raw `ConvertAll`** | **54 of 244** |
| raw `ConvertAll` vs raw `ConvertAll` (control) | **0 of 244** |
| documents any post-pass changes | **46** (`merge_carriers` 36, `merge_baselines` 22, `page_fit` 3, `rowgap` 0, `linebox` 0) |
| the 8 remaining | the OCR-sidecar scans (`hand-note-*`, `scan-*`) that need the OcrHook |

46 is exactly the claim's "about 46", and the 46 are the documents the **Python post-passes** rewrite —
`_merge_carriers`, `_merge_baselines`, `_page_fit`, `_rowgap`, `_linebox` — which the corpus path runs
(`:485-489`, `:1208-1213`) and a bare `ConvertAll` run does not. This is the same instrument error
`verify_sample` records at `corpus-convert.py:1421-1425`:

> "convert_one() folds the anchorShape() carrier paragraphs with _merge_carriers() before it keys the
> file, and this check did not, so it reported 44 of 244 documents 'not what the engine writes' on 16 Dec
> when the difference was entirely that one post-pass."

and `cache-vs-build.py:100-118` ("ConvertOne builds a DIFFERENT DOCUMENT"). The claimed 72/33 pair does
not reproduce here (my control was 0, not 33), so I cannot confirm those two numbers; the 46 matches.

## 6. Fix

1. `corpus-convert.py:491`, `:1216`, `:1139`: `write_key(..., _docx_sig(docx))` instead of
   `os.path.getsize(docx)`; delete the `isinstance(_stored, int)` branch at `:1102-1104`. `_docx_sig`
   (`:1027-1048`) already exists and is what the docstring at `:1099` claims is in use.
2. Companion: `build()` should re-convert the names `_bodies_drift()` returned instead of relying on
   `force and _txt_old(p)` (`:1284-1285`), so a drift report is acted on rather than re-stamped.

## 7. Hygiene

The repository was not modified. `pod-prep.sh` and its hooks appended to `tools/p2w-bench/TIMELINE.jsonl`
and `TRACE.md`; both were restored with `git checkout --` and `git status --short` is clean. The cache and
scratch directories are outside the clone.

## Open questions

- The claimed control of 33 differing documents in a same-build comparison was not reproducible here
  (raw-vs-raw gave 0 of 244, consistent with `FINDINGS/writer-determinism-ZIP-MTIME-ONLY-26NOV-relay.md`).
  The other agent's conversion command for the "fresh" set was not stated, so the 72/33 pair cannot be
  attributed with certainty; the 46 matches the post-pass count exactly.
- Whether the other agent's cache carried keys with a hash in the `docx` field (from an earlier revision
  that wrote `_docx_sig`) is not stated; this tree's writers emit a size.
