# 26 DEC — `regress.py` now sees a Google check a MOVED document lost: the name set, for the rows the count clause cannot reach

**Run:** fixer, 26 Dec 18:5x IST slot · **Stage D** (the pipeline itself) · **Tool:** `tools/p2w-bench/regress.py`

## The hole (found by the 12:50 run, recorded and not fixed)

`FINDINGS/26DEC-regrB-01-REGRESS-DROPS-THE-BASELINE-OF-A-MOVED-DOCUMENT-AND-CANNOT-SEE-A-LOST-GOOGLE-CHECK-26DEC-fixer.md`
names it in three lines:

* `google_failed_committed()` puts a document in `HEAD_STALE` when its committed verdict was taken on
  a `word/document.xml` this build does not emit - which is EXACTLY the set a change moved.
* the consumer loop then does `g_before.pop(_d, None)` and prints
  `docx: NO BASELINE <name> ... the new number is the first true one, not a regression`.
* the only Google clause left is `g_after[d] > g_before[d]` - a **count**, and only for documents
  still in `g_before`. So every document a change moved was outside the "no document gets worse"
  clause by construction, and a document that lost one check while gaining another is invisible even
  to the count.

Measured on the encoding attempt 3 arm: `Prakashan_Print_Fidelity_Handbook` moved, LOST
`13_text_colours` in Google, and its count went 29 -> 28. `regress.py --check` passed the change.

## The fix (59 added lines in `regress.py`, nothing removed)

* `HEAD_FAILED_NAMES` / `NOW_FAILED_NAMES`: `{document: (set(failed names), checks_stamp)}`, filled
  by `google_failed_committed()` and `google_failed_now()` beside the counts they already read, and
  cleared at the top of each so a second call in one process cannot inherit a first call's rows.
* a new clause in `docx_regressions()` directly after the Google count clause: for each `_d` in
  `HEAD_STALE`, compare `set(now) - set(head)` and refuse when it is non-empty, naming the document
  and the check.
* **the name comparison is made only when both records carry the same `checks_stamp`.** Two check
  codes name the same defect differently, and a re-score in which no document got worse must not
  read as a loss - the same rule `CROSS_STAMP_DISP` already applies to displacement. A row whose two
  stamps differ is NAMED and skipped, never dropped silently.
* nothing else changed: a document whose bytes did NOT move is still judged by the count clause; a
  row that gained a check still passes.

## Tested, three ways (the working-tree record of `365_recipe_card` was edited and restored)

`_docxml_sha` was monkeypatched to make that one HEAD row stale (the state an arm puts a moved
document in), then `docx_regressions()` called:

| scenario | expected | measured |
|---|---|---|
| stale row, same count, one name swapped in (`13_text_colours` for `60_text_column_right_edge`) | REFUSED | REFUSED - "1 document(s) whose bytes this change moved newly fail Google check(s) the committed verdict passed: 365_recipe_card newly fails 13_text_colours" |
| stale row, count DOWN (a gain) | pass | pass, `worse=0`, `msg=''` |
| stale row, new name, `checks_stamp` differs | named and skipped | skipped with the "two check codes do not name the same check" line, `worse=0` |
| clean tree at HEAD | PASS | `regress.py --check` PASS, 4.2 s |

`python3 -m py_compile regress.py` clean. `selfcheck.py` after the change: 219 tools, 0 broken.

## Why it matters

Every attempt that moves a document's bytes escaped the "no document gets worse" clause. This is
the clause the user's rule 3 (no document gets worse) is enforced by, and it now reaches the
documents a change actually touches.
