# The gate is pod-independent again after the manifest re-record - verified on a fresh clone

29 Dec 2026, fixer slot 09:19 IST. Sub-agent `podd-01`, read-only, on a fresh clone of
`kavopdf/app` with no `/scratch/work/p2w` at all (no build, no corpus, no `.stamp`).

## The question

Commit `973524688` re-recorded `benchmarks/DOCX-HASHES.json` for the tree engine
`315bbe2480f682a8` (its `at` was 7 h older than the newest engine commit, so
`gverify._manifest_docxml` refused it and `_record_current` fell back to an engine-string
compare that called the store stale). Does the same commit now read CLEAR on a cold pod?

## Answer: POD-INDEPENDENT

- Fresh clone, no build: `snapshot.status()` -> `open=0 undecided=0 open_ids=[] undecided_ids=[]`,
  `frozen=68 deferred=124 verdict='CLEAR'`. `snapshot.py` prints "68 frozen, 0 still open".
  `classpick.py` no longer refuses (`refusals 0/0`).
- `gverify._manifest_docxml('60_page_border')` ->
  `83032e2078182c68e3bdacf5e783787b7f0332158fbe8b378219773047078887` (non-empty).
  Manifest `at` 2026-12-29T04:00:41 >= newest `app/src` commit 2026-12-29 02:00:25.
- Counterfactual: the same tree with only the manifest `at` set back to `2026-12-28T23:11:02`
  reproduces the "before" reading exactly - 4 open, 3 undecided
  (`regression:60_page_border`, `regression:itr-computation-with-slab-table`,
  `regression:332_bom_on_drawing`, `regression:333_datasheet_spec_tables`) and
  `_manifest_docxml` -> None. The re-record is the whole difference.

## Residue that decides nothing (named so the next run does not chase it)

- `classpick.py:519-527 _solo_counts()` reads `/scratch/work/p2w/.stamp` directly: on a cold
  pod it gives no filter (18_displacement solo on 50 documents), on a built pod 0. It feeds
  only the leverage score, not any refusal.
- `gverify.py:1266` - the LO refresh planner skips documents with no local `.docx` (plans 0 on
  a cold pod). A work plan, not a verdict.
- `gverify.py:508` - the 244 `benchmarks/gverify-lo` records carry no `docxml`, so they take
  the engine-string rule; all 244 are stamped `315bbe2480f682a8` so they read current on both
  pods.
