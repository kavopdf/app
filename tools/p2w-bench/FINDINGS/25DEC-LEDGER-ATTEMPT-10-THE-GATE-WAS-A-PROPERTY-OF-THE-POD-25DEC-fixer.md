# 25 Dec — `defect-group-big:ledger`, attempt 10 of 10 — the gate was a property of the pod

**Row:** `defect-group-big:ledger` (frozen 07 Dec, 9 attempts at the start of this run -> 10 -> SKIPPED).
**Landed:** commit `7b6713a56` (`gverify.py`, +70 lines). No engine change, no corpus byte moved.
**Effect on the gate:** snapshot open **17 -> 16** (the row closes at its 10th attempt).

## What was measured

Two clones of ONE commit (engine `f909929be1cbc03c`) disagree about how many frozen rows are open.

| | built pod | fresh clone, no corpus `.docx` |
|---|---:|---:|
| `gverify._record_current`, Google records current | **244 of 244** | **212 of 244** |
| `pending.py --json`, rows | 153 | 154 |
| `pending.py --json`, `regression:` rows | 66 | 75 |
| `snapshot.status()`, frozen rows open | **17** | **19** |

The cold-pod column was measured by pointing `gverify.OUT` at an empty directory and clearing
`_DOCXML_CACHE` (a fresh sandbox has no `/scratch/work/p2w/out`); the same run was then repeated with
the patch in place.

The two extra frozen rows are `regression:332_bom_on_drawing` and
`regression:333_datasheet_spec_tables`. Both store records carry a `docxml` that IS the hash this
pod's build emits:

    332_bom_on_drawing        store docxml ec9c1c63d147ae20  pod build ec9c1c63d147ae20  current: True
    333_datasheet_spec_tables store docxml ccb75243a0bad6c6  pod build ccb75243a0bad6c6  current: True

On a built pod `_record_current` answers by bytes and the row is a proxy row (not work). On a cold pod
`_docxml_sha` answers None and the rule fell back to the **engine string**: the record's engine is
`64b0ff96`, the tree's is `f909929b`, so the record read "not current" and the document re-entered the
queue as a fresh regression. Nine documents did that; two of them are frozen ids, so the gate a run
reads says 19 on a fresh clone and 17 on a warm pod for one commit.

## The change

`benchmarks/DOCX-HASHES.json` is committed and is written by `corpus-changed.py --record` after a
corpus build: the sha256 of `word/document.xml` per document — the same quantity `_docxml_sha`
hashes out of the build and `_record_current` compares with the record's `docxml`. `regress.py`'s
`moved_vs_head()` already reads it as "the manifest of the last landed build".

* `gverify._manifest_docxml(name)` reads that manifest (cached, one load) and returns the hash, or None.
* `_record_current` uses it **before** the engine string when `_docxml_sha` is None.
* **Freshness fails closed:** the manifest is trusted only when its `at` is at or after the newest
  commit touching `app/src` (read with `git log -1 --format=%ct`); otherwise None and the engine rule
  decides exactly as before. A pod with no git gets None too.

## After

    cold pod:  244 of 244 Google records current   (was 212)
               pending 153 rows / 66 regression rows (was 154 / 75)  - identical to the built pod
               332/333 current
    warm pod:  243 verified, 28 clean google, 74 clean LO, 0 refused, snapshot 17 open - unchanged
    guard:     a manifest older than the engine commit answers None (tested both directions)
    regress.py --check PASS; no engine change, no corpus byte moved.

## What this does not do

It does not make any document clean: the ledger group owns no Google check. It removes a gate count
that depended on which pod asked the question — a run on a fresh clone was reading two frozen rows
open that the repository does not owe.
