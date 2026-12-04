# carrA-02 carrier merge - LANDING PLAN (superseded 04 Dec)

> **STATUS 04 Dec: REFUSED.** The patch moves zero documents in Google and costs a full 244-document
> reconversion. The evidence and the decision are in
> `carrA-02-LANDS-ZERO-CLEAN-DOCUMENTS-04DEC-agent.md`. The plan below is kept as the record of what
> landing it would take, not as work to do.

# Landing plan — the carrier-merge cache key (kavopdf/app, `tools/p2w-bench`)

**Prepared 04 Dec 2026 on a fresh clone of `kavopdf/app` @ `ac0e2510` ("claim: fixer takes the slot").
Nothing was committed, pushed or deleted. The repo tree is unmodified apart from the patch below being
written to `/scratch/output`; the only working-tree changes are the three bookkeeping files the
instructed `tools/install-gate.sh` run wrote itself (see §7).**

---

## 1. Answer in one line

| question | answer |
|---|---|
| cache key, file:line | **`tools/p2w-bench/corpus-convert.py:425`** — `write_key()` writes `{"engine", "pdf", "docx", "at"}`; the `engine` half is computed by `engine_sources()` at **`corpus-convert.py:137-161`** over `app/src/main/java/com/kavopdf/app/engine/*.java` only. The **second** gate, the corpus-level stamp, is **`corpus-convert.py:200-202`** (`write_stamp`) read by `ensure()` at **`corpus-convert.py:647-648`**. |
| does the existing patch apply? | **No.** `git apply --check tools/p2w-bench/FINDINGS/carrier-merge-key.patch` fails with `error: tmp/cc_new.py: No such file or directory`. **No hunk is rejected on content** — all six hunks still match today's file (verified: with the header corrected the patch applies cleanly and compiles). The failure is the patch's own `+++ /tmp/cc_new.py` header. |
| new patch | **`/scratch/output/carrier-merge-key-v2.patch`** — applies cleanly: `git apply --check` passes in the clone (10 hunks). |
| verification command | `python3 tools/p2w-bench/corpus-slice.py --only 65_two_col_full_width_figure_caption -j 1` then the same with `--only 69_two_col_legal_numbered_clauses`, followed by the carrier census in §5. |

---

## 2. The cache key, exactly

The corpus cache is `/scratch/work/p2w/out` (`corpus-convert.py:54`). A per-document key is
`/scratch/work/p2w/.keys/<stem>.json`. Three places decide whether a cached `.docx` may be skipped:

| # | location | what it holds / does |
|---|---|---|
| 1 | `corpus-convert.py:137-161` `engine_sources()` | SHA-256 over `app/src/main/java/com/kavopdf/app/engine/*.java` (excluding `TxtWriter.java` for the docx cache), truncated to 16 hex. **This is the "list of resources folded into the key"** — and it is a directory of Java sources, so a Python post-processor is invisible to it. |
| 2 | `corpus-convert.py:420-431` `write_key()` | writes `{"engine", "pdf", "docx", "at"}` — the per-document key. Line 425 is the dict, line 426 the write. |
| 3 | `corpus-convert.py:433-462` `doc_fresh()` | the skip test: key present (line 436) → `k["engine"] == engine_now()` (**447-448**) → `k["pdf"] == pdf_sig(src)` (449-452) → `_docx_ok()` (453-454). |
| 4 | `corpus-convert.py:464-489` `adopt_legacy()` | the only key-issuing path with **no merge in front of it**: it certifies a `.docx` this build did not write (progress-file engine + mtime), then `write_key(...)` at line 489. |
| 5 | `corpus-convert.py:199-203` `write_stamp()` | the corpus-level key `{"engine", "txt_engine", "documents", "at"}` in `/scratch/work/p2w/.stamp`. |
| 6 | `corpus-convert.py:647-648` `ensure()` | if the stamp matches, `--ensure` prints "corpus is warm … nothing to rebuild" **without ever consulting a per-document key**. |
| 7 | `corpus-slice.py:142-145` | the consumer: `doc_fresh()` → skip; `adopt_legacy()` → skip; otherwise convert. |

`merge-anchor-carriers.py` lives at `tools/p2w-bench/merge-anchor-carriers.py` and is loaded by
`_merge_carriers()` (`corpus-convert.py:297-345`). It is not in `app/src/main/java/.../engine`, so
**none of 1-6 can see it move**, which is the stated defect.

Where the merge is already wired in today's tree (this landed after the 03 Dec findings):
`convert_one()` at `corpus-convert.py:287` and `convert_shard()` at `corpus-convert.py:538-542` — both
merge *before* writing the key. The two entrances that still bypass it are `adopt_legacy()` and the
`except` branches of `convert_shard()` (`corpus-convert.py:559-563`).

---

## 3. Does the existing patch apply? — No, and precisely why

```
$ cd /scratch/work/CS
$ git apply --check -v tools/p2w-bench/FINDINGS/carrier-merge-key.patch
Checking patch tmp/cc_new.py...
error: tmp/cc_new.py: No such file or directory
```

* **Cause:** the patch's second header is `+++ /tmp/cc_new.py` — a scratch path from the 03 Dec
  session. `git apply` uses the post-image path as the destination, so with the default `-p1` it tries
  to patch `tmp/cc_new.py`, which does not exist. It aborts before looking at a single hunk.
* **No hunk fails on content.** I re-ran it with only that one header rewritten to
  `b/tools/p2w-bench/corpus-convert.py`: all six hunks applied cleanly (`Applied patch … cleanly`) and
  the result compiled (`python3 -m py_compile`). The hunks land at offsets of +1 to +6 lines because
  the file has grown since 03 Dec (700 lines now).
* **It is also incomplete for today's tree**, independent of the header: it patches only the
  per-document key. The stamp (`write_stamp`/`ensure`) is untouched, so with a matching stamp
  `--ensure` still answers WARM and the corrected merge is never reached. That is the hole v2 closes.

---

## 4. The new patch — `/scratch/output/carrier-merge-key-v2.patch`

Ten hunks, all in `tools/p2w-bench/corpus-convert.py`; `git apply --check` passes in the clone.
It is the 03 Dec patch rebased on today's file, with the stamp gap added.

| hunk | where | what it does |
|---|---|---|
| A | before `_docx_ok()` (`+345`) | adds `MERGE_HELPER_VERSION` and `_merge_fingerprint()` — SHA-256 of `merge-anchor-carriers.py` **plus** a version string, so a change to `_merge_carriers()` itself (the loader and the `except` policy live in this file) also moves the key. Cached in a module global; degrades to `"unknown"` if the script is unreadable, so it can never make every document stale on every run. |
| B | `write_key()` (`+460`) | the per-document key records `"merge": _merge_fingerprint()`. |
| C | `doc_fresh()` (`+485`) | `k.get("merge") != _merge_fingerprint()` → not fresh. A key with no `merge` field is by definition pre-post-processor and is re-converted once. |
| D | `adopt_legacy()` (`+529`) | `_merge_carriers(docx)` **before** `write_key(...)`: no key is ever issued for a file the merge has not seen. |
| E | `convert_shard()` (`+555`, `+608`) | `_merge_written(srcs, out)` in both `except` branches: a shard killed at the 280 s ceiling merges the `.docx` files the JVM already wrote. |
| F | `write_stamp()` (`+199`), `ensure()` (`+715`, `+726`), `status()` (`+750`) | the corpus-level stamp records `merge` and `--ensure` refuses WARM when it differs, with a named reason printed. Without this, hunks A-E are unreachable: `--ensure` is the call a run actually makes. |

Minimal core is A-C (the key becomes sensitive to the post-processor); D-F are what make that
sensitivity *arrive*. They are one file, ~80 added lines, no new dependency (`hashlib` and `os` are
already imported at `corpus-convert.py:34,37`).

---

## 5. How to verify — one paragraph

Apply the patch to the clone (`cd /scratch/work/CS && git apply /scratch/output/carrier-merge-key-v2.patch`),
then convert the two documents the defect is measured on with
`python3 tools/p2w-bench/corpus-slice.py --only 65_two_col_full_width_figure_caption -j 1` and
`python3 tools/p2w-bench/corpus-slice.py --only 69_two_col_legal_numbered_clauses -j 1` — on a cache
that already holds an unmerged `.docx` for them this run reaches `adopt_legacy()`, merges the file and
only then writes the key, and it will print "*… is already converted on this engine - nothing to do*"
because the adoption happens inside `missing()`; on a cold cache the same two commands go through
`convert_shard()`, which merges before keying. What proves the merge write survived is the carrier
census below run on `/scratch/work/p2w/out/<stem>.docx` **after** the command: **65 must go 25 → 1 and
69 must go 36 → 1** carrier paragraphs (pre-patch both stay at 25 and 36 while the run reports success),
the `.docx` byte size must change, `/scratch/work/p2w/.keys/<stem>.json` must exist and contain
`"merge": "df148dfd4f218eaf"` — and `merge-anchor-carriers.py /scratch/work/p2w/out --dry-run --only
65_two_col_full_width_figure_caption` must print nothing, because there is no longer a group of
consecutive carriers left to fold. A key that says `merge=…` while the file still carries 25 carriers is
the defect, not the fix, so always read the carrier count and not just the key.

Census (read-only, prints carriers and how many *would* fold):

```python
python3 - <<'EOF'
import importlib.util, os, zipfile
sp = importlib.util.spec_from_file_location("mac", "tools/p2w-bench/merge-anchor-carriers.py")
m = importlib.util.module_from_spec(sp); sp.loader.exec_module(m)
for s in ("65_two_col_full_width_figure_caption", "69_two_col_legal_numbered_clauses"):
    p = "/scratch/work/p2w/out/%s.docx" % s
    xml = zipfile.ZipFile(p).read("word/document.xml").decode("utf-8")
    ps = m.paragraphs(xml)
    n = len([t for t in ps if t[1] >= 0 and m.RUN_ONLY.match(xml[t[1]:t[2]])])
    print("%-45s carriers=%d would_fold=%d bytes=%d" % (s, n, m.merge_page(xml)[1], os.path.getsize(p)))
EOF
```

---

## 6. Evidence collected on this pod (04 Dec)

**The defect is live right now, on today's tree, in the real cache.** The instructed
`tools/install-gate.sh` run compiled the engine and drove `regress.py --check` → `corpus-convert --ensure`,
which was killed at the 300 s call limit. It left 153 `.docx` and 137 keys in `/scratch/work/p2w/out`
and `.keys` (no `.stamp`). Documents 65 and 69 are among the 16 written **without** a key, and
`.progress.json` names the current engine (`e2e92d44fae74de4`, written 19:34:10) while their `.docx`
mtime is 19:37 — so `adopt_legacy()` will certify them on the very next slice.

Census of the real cache before any change:

```
65_two_col_full_width_figure_caption    paragraphs=46  carriers=25  would_fold=24  bytes=9101
69_two_col_legal_numbered_clauses       paragraphs=48  carriers=36  would_fold=35  bytes=7798
```

`adopt_legacy()` run on **copies** of those two files in `/scratch/work/demo` (the real cache was not
touched), unpatched vs patched:

```
== BEFORE (current tree, unpatched)  engine_now=e2e92d44fae74de4
   65_…  carriers 25 -> 25 | adopt_legacy=True | doc_fresh=True | key.merge=None
   69_…  carriers 36 -> 36 | adopt_legacy=True | doc_fresh=True | key.merge=None
== AFTER  (v2 patch applied)
   65_…  carriers 25 ->  1 | adopt_legacy=True | doc_fresh=True | key.merge=df148dfd4f218eaf
   69_…  carriers 36 ->  1 | adopt_legacy=True | doc_fresh=True | key.merge=df148dfd4f218eaf
```

i.e. before the patch the cache says "fresh, nothing to do" about a document that still carries 25
carrier paragraphs — the exact reported symptom — and after it the same call folds them to 1 and the key
carries the fingerprint.

Key-level tests on the patched copy: a key with **no** `merge` field → `doc_fresh` False; a key with a
**wrong** `merge` → False; a key just written by `write_key()` → True. Touching
`merge-anchor-carriers.py` moves the fingerprint (`df148dfd4f218eaf` → `bf5032daa6664c24`) and the
existing key immediately reads stale. `write_stamp()` now emits
`{"engine": …, "txt_engine": …, "merge": "df148dfd4f218eaf", "documents": …, "at": …}`, and with the
real cache (153 of 244 documents, no stamp) `ensure()` correctly answers COLD.

---

## 7. What this costs, and what is owed before it can land

* **Every existing key and the stamp become stale**, by design: no key on disk carries `merge`. The
  next `--ensure` therefore pays a full 244-document conversion (~2-3 min sharded, more on 2 cores).
  This is the same debt the 03 Dec findings recorded, and it is why the patch has been refused by decision - see `carrA-02-LANDS-ZERO-CLEAN-DOCUMENTS-04DEC-agent.md` (04 Dec).
* The commit gate (`tools/install-gate.sh` → `.git/hooks/pre-commit` → `regress.py --check`) must pass
  on that rebuilt corpus **before** any commit. No commit, push or deletion was performed here.
* **Side effects of the instructed setup command, disclosed:** `bash tools/install-gate.sh` ran
  `pod-prep.sh` (corpus, JDK, libs, engine compile) and then the hook, and the hook's
  `corpus-convert --ensure` was still running when the 300 s call limit killed it. That run modified
  three tracked bookkeeping files — `tools/p2w-bench/ROUND.json`, `RUN.json`, `TIMELINE.jsonl` — and
  populated `/scratch/work/p2w/out` (153 `.docx`) and `/scratch/work/p2w/.keys` (137 keys). Nothing was
  reverted (reverting would itself be a write) and no corpus PDF was modified; `git diff --stat` shows
  only those three files.
* The patch does **not** fix the merge itself; it makes the cache unable to lie about it. If a document
  still shows carriers after the patch, `_merge_carriers()` now writes the exception to stderr
  (`corpus-convert.py:341-343`) — read that before blaming the key.

---

## 8. Files

| path | what |
|---|---|
| `/scratch/output/carrier-merge-key-v2.patch` | the patch; `git apply --check` passes in `/scratch/work/CS` |
| `/scratch/output/CARRIER-MERGE-LANDING-PLAN.md` | this document |
