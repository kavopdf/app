# Why the LO leg cannot certify an engine change

Read at HEAD `28bc36996`, tree clean. Repo untouched.

## (a) `lo-leg : BLIND` — regress.py

`regress.py:787` `_fp = engine_fingerprint("docx")` (sha256 over every `engine/*.java` name+bytes,
`TxtWriter.java` excluded, :123-147). Then :797 `if _e == _fp:` over each `benchmarks/gverify-lo/*.json`
`.get("engine")` (:789-796), and :801-802 `if _off and not _on:` → BLIND with `_off`. That `engine`
field is written by `verify_google.py:6986` `"engine": _engine_head()` = `engine_fingerprint("docx")`
of the tree **at render time** (:5140-5170), reached only via `gverify.py:667 collect_lo()`.
Measured now: all **244** rows carry `807d2127417fe090`, HEAD's fingerprint; the patched tree is
`2fc773b925a2da1b` → `_on=0,_off=244`. The check is right. The run's "full LO re-measure" was
`p2w.py --force` (share@5 vs source PDF), a different instrument; only `gverify.py --lo-stale` writes
`gverify-lo/`. The same mismatch prints `ENGINE CHANGED (docx)` at :1190-1192 against
`ENGINE-STAMP.json` (:1057-1061).

## (b) `8 document(s) carry a score that predates the .docx` — rank.py:189-199

R3 fires only on the mtime fallback, reached only when the record has no `key.docx` or it differs
from the disk digest: :190 `_named = _key.get("docx")`, :194 `_same = (_named == p2w._docx_key(d))`,
:197 `if not _same and os.path.exists(d) and _mtime(d) > _mtime(f):`. So those 8 scores do **not**
name the `.docx` on disk. The relay's "identical bytes, so their key still matches" cannot produce
this refusal — identical bytes give an identical digest (`p2w.py:745-759`), `_same` would be True.
Their records are one conversion behind; re-measuring alone does not clear it because
`corpus-slice.py` rewrites every `.docx` *after* the scoring pass, and `p2w.py`'s skip test is
`_reusable()` (`p2w.py:821-840`) on the whole `{docx,pdf,instrument}` key, not rank's
`key.docx`-only question.

## (c) What carries a fingerprint

`benchmarks/RANKING.csv`: 21 columns, 244 rows, **no engine column, no metadata row** — none. Its
only engine claim is `benchmarks/STATE.json` `"engine"`, written by `rank.py build_state` →
`gate.engine_id()` (gate.py:397-422: HEAD engine commit + sha1 of the uncommitted engine diff). It
says `ad7004ec6+7d1ea95b15`; on this tree it returns `4ec78d7c6`. Writers: `p2w.py rank()` →
`/scratch/output/RANKING.csv`, then `gate.publish_ranking()` (gate.py:294-315); `rank.py` drives
both. `ENGINE-STAMP.json` = `{"txt":"d4a98ed8996f9fa1","docx":"807d2127417fe090"}`, written only by
`regress.py --stamp` (:1057-1061); it matches HEAD (recomputed) and differs from the patched tree.

## (2) The 11-document rise: a key, not variance

Every score compares a PDF soffice made against the source (`p2w.py:773-777`: "a different
LibreOffice is a different instrument even when the .docx bytes are identical"). Its identity is
`_soffice_stamp()` = `"%d-%d" % (st.st_size, int(st.st_mtime))` of `SOFFICE_BIN` (:773-781), hashed
into `_instrument_key()` (:786-799); the render cache key is `_stamp(dx)=f"{size}:{int(mtime)}"`
(:691-696). `/usr/bin/soffice` is a symlink to a `#!/bin/sh` launcher (LibreOffice 7.4.7.2), so the
recorded identity is a script's size+mtime, which cannot separate two LibreOffice builds; `PRE`/
`DIST` are per-pod (:89,102). The committed table and today's therefore came from renderers the
pipeline cannot prove equal — not noise, not the engine, an unrecorded instrument.

## (3) Fixes, in order

1. **Renderer identity first** — `p2w.py:780-781`, replace size/mtime with a digest:
   `return hashlib.sha256(open(SOFFICE_BIN,'rb').read()).hexdigest()[:16]`. This edits `p2w.py`,
   whose own bytes are hashed into `_instrument_key()`, so every stored score becomes non-reusable:
   the following full pass is the cheapest moment to clear (b) too.
2. **Re-measure:** `python3 tools/p2w-bench/score-slice.py` (repeat until `DONE`). Then list records
   whose `key.docx` does not name the disk `.docx`:
   `python3 -c "import sys;sys.path.insert(0,'benchmarks');import p2w,json,os;print([os.path.basename(f)[:-5] for f in p2w.results() if (json.load(open(f)).get('key') or {}).get('docx')!=p2w._docx_key(p2w.DOCX+'/'+os.path.basename(f)[:-5]+'.docx')])"`
   — for each name printed, `rm -f /scratch/work/p2w/dist2/<doc>.json` and re-run step 2.
3. **LO leg, on the tree to be certified:** `python3 tools/p2w-bench/gverify.py --lo-stale 244`
   (repeat until "0 still stale") — the only writer of `benchmarks/gverify-lo/`.
4. **Publish and stamp:** `rank.py --dry-run` → `rank.py` → `regress.py --stamp --only docx` →
   `regress.py --check` (all under `tools/p2w-bench/`).
