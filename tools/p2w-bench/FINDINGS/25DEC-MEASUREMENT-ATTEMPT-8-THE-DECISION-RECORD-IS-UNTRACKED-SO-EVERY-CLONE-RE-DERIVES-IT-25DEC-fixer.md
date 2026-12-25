# 25 Dec — `defect-group-big:measurement`, attempt 8 of 10 — the page-fit decision record landed by attempt 7 is UNTRACKED, so every fresh clone re-derives it

**Row:** `defect-group-big:measurement` (7 attempts at the start of this run -> 8).
**Landed:** the measured record `tools/p2w-bench/PAGE-FIT-DECISIONS.jsonl` (6 decisions, from this
pod's 244-document conversion at engine `f909929be1cbc03c`). No engine change, no code change.

## The defect, measured

Attempt 7 (commit `16dd460c1`) made `_fit_costs` read a recorded decision from
`tools/p2w-bench/PAGE-FIT-DECISIONS.jsonl` and append one when it measures. Its own finding said
"Inert today: no PAGE-FIT-DECISIONS.jsonl exists in the tree" — and it still does not: the file is
written to `HERE` (`corpus-convert.py:699`) and **nothing commits it**.

    git ls-files tools/p2w-bench/ | grep -i page-fit     -> no .jsonl
    git show HEAD:tools/p2w-bench/PAGE-FIT-DECISIONS.jsonl -> fatal: path does not exist in HEAD

So `_pf_decisions()` on a fresh clone: `open(...)` raises FileNotFoundError, swallowed at
`corpus-convert.py:686-687` -> `{}`. `_fit_costs` then falls through to `_share5(unfitted)` and
`_share5(fitted)` (two LibreOffice renders) exactly as at HEAD before attempt 7 — and a render that
does not come back still returns False ("keep the fit"), which is the branch that produced the
`52181ee5 <-> dab66ccb` alternation (50 measurements, 8 engine stamps, one-for-one with 44/47 vs
45/47) this row is about.

## Measured, before and after (same document, `_share5` stubbed, share5 call counter)

Document `table-across-page-break-repeated-header`, key `_pf_key(unfitted)` = `52181ee5…d833`.

    BEFORE  (record file absent = fresh clone):  _pf_decisions() = {}        _fit_costs -> True  share5 calls: 2
    AFTER   (record file present, committed):    _pf_decisions() = 6 keys   _fit_costs -> True  share5 calls: 0

The answer is the same (`True` = restore) but before it costs two renders that can fail, after it
costs none and cannot flip. The 6 recorded decisions (this pod's conversion, 06:25-06:27 UTC):

    one-page-rotated-180-degrees            costs=true   a 43.32  b 67.85
    Prakashan_Print_Fidelity_Handbook       costs=false  a 68.53  b 68.08
    041122-Account_Opening_Form             costs=false  a 99.02  b 99.02
    Account_Opening_Form_Fillable_filled    costs=false  a 99.02  b 99.02
    table-across-page-break-repeated-header costs=true   a  2.01  b 32.40
    very-long-single-column-table           costs=true   a  2.36  b 41.32

## Why committing it is safe and why the key holds

* `_pf_key` is `sha256(word/document.xml)` of the **unfitted** (writer's) document
  (`corpus-convert.py:657-666`), so the record is a fact about the writer's bytes for the engine in
  the tree (`f909929be1cbc03c`). An engine change moves the key and the entry stops matching — it
  is a cache that expires, not a rule that can go stale.
* No `.docx` byte moves: the recorded answers are the answers the same conversion measured, so
  `regress.py --check` PASS and the 244 converted documents are unchanged.
* The file is the same shape as `ATTEMPTS.json` — a committed file the runs append to.

## What is left on this row (not attempted here)

* `_share5`'s retry (`corpus-convert.py:633-638`) sits inside a `try` that returns None on any
  exception (`:639-640`), so an exception on attempt 1 still bypasses attempt 2.
* `_keep is None` at `:598` still keeps the fit with no line in any log.
* `_pf_record` skips a key already in memory (first measurement wins) but `_pf_decisions` loads
  every line and the last wins (`:683`) — duplicate lines from parallel workers resolve backwards.
* Which of the three keep branches fires on the alternating runs is still not established; the
  record removes the dependence on the answer, not the cause.
