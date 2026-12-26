# regress.py --check drops the baseline of a document whose bytes moved, and compares counts and never check names

26 Dec 2026, fixer. Found while measuring the encoding attempt 3 arm (a document lost
`13_text_colours` in Google after its `word/document.xml` moved). Read-only sub-agent audit.

## The hole, in three lines of the gate

* `google_failed_committed()` (regress.py ~998) puts a document in `HEAD_STALE` when
  `_verdict_on_this_build()` says the committed verdict is not about these bytes —
  `_verdict_on_this_build` (~1105) compares only the docxml hash: `now == was`.
* the consumer loop (~1590-1595) then does `g_before.pop(_d, None)` and prints
  `docx: NO BASELINE <name> ... the new number is the first true one, not a regression`.
* the only Google clause left is (~1771) `g_after[d] > g_before[d]` — a **count**, and only for
  documents still in `g_before`. Prakashan was gone from `g_before`, and its count went DOWN
  (29 -> 28) while its failed **name set** gained `13_text_colours`. `_fail_count` reads counts,
  never names.

## What the gate printed on the arm

    docx: NO BASELINE Prakashan_Print_Fidelity_Handbook  HEAD verdict is on engine 658d89848a3cca19
          / document.xml 8180b764, which this build does not emit - the new number is the first
          true one, not a regression
    docx: no document got worse, and no new one joined the debt

and the only refusal was `ENGINE CHANGED (docx): ... Re-measure, then --stamp`. Once the engine
tables are stamped, `d_bad` is empty and the gate PASSES a commit that lost a Google check on a
document whose bytes moved. Nothing else in `--check` or the tools it calls (`scope.py`,
`corpus-slice.py`, `google_safe.py`) compares old and new failed names.

## The smallest fix (not applied this run)

In `docx_regressions()`, for each `_d in HEAD_STALE`, compare HEAD's `benchmarks/gverify/<name>.json`
`failed` set with the working-tree record's `failed` set, and append to `worse` for every name in
`set(new) - set(old)` ("Google newly fails 13_text_colours on the moved bytes"), only when both
records carry the same `checks_stamp`. Name set, not count: this arm's count went down.

## Why it matters

Every attempt that moves a document's bytes escapes the "no document gets worse" clause by
construction — the clause only ever compared documents whose bytes did NOT move, i.e. the ones a
change cannot have hurt. This run's arm would have been committed by the gate on the stamp alone.
