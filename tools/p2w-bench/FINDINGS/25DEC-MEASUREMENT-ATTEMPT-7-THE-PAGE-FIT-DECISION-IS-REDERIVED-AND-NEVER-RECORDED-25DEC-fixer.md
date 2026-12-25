# 25 Dec — `defect-group-big:measurement`, attempt 7 of 10 — the page-fit decision is re-derived every conversion and never written down

**Row:** `defect-group-big:measurement` (6 attempts at the start of this run -> 7).
**Landed:** commit `16dd460c1` (`corpus-convert.py`). No engine change. Inert until a build records a decision.

## The defect, measured

`_fit_costs(unfitted, fitted)` (`corpus-convert.py`) asks one question on every conversion: does
undoing the page fit cost share5? It answers with two LibreOffice renders (`_share5`) and a
comparison, and it never writes the answer down. A render that does not come back returns `False`
(= keep the fit).

Read from the committed store (`benchmarks/gverify/table-across-page-break-repeated-header.json`,
109 records 16-25 Dec): the record's `docxml` **alternated** between two hashes — `52181ee5` (fit
restored, 44/47) and `dab66ccb` (fit kept, 45/47) — for **50 consecutive measurements across 8 engine
stamps**, one-for-one with the score, with no commit touching the pass. The same writer bytes get two
answers because the answer is taken again every time instead of being recorded.

## The change

* `_pf_key(path)` = sha256 of `word/document.xml` of the **unfitted** document (the writer's bytes —
  the fit has already been applied when `_fit_costs` is called).
* `_fit_costs` returns the decision recorded under that key in `PAGE-FIT-DECISIONS.jsonl` when one
  exists, and appends the decision when it measures one (first measurement wins; a per-key append,
  so parallel workers do not rewrite each other).

## Measured, before and after (`_share5` stubbed, same .docx both sides)

    HEAD     first=True   second=False  share5_calls=4
    PATCHED  first=True   second=True   share5_calls=2      decision recorded, reused

`second` is the same bytes with a render that returns `None` this time: at HEAD the answer flips to
"keep the fit" and the document's bytes move; patched, the recorded answer is reused.

**Inert today:** no `PAGE-FIT-DECISIONS.jsonl` exists in the tree, so no document's bytes move until
a build records a decision. `regress.py --check` PASS; no engine change.

## Not established

Which of the three keep branches fires on the alternating runs. `b <= a + 0.05` and the
`_keep is None` path are still unlogged (the `a is None or b is None` branch was logged by
697cd21c3). Recording the decision removes the dependence on which branch fired — the recorded
answer is reused — but it does not say why the answer differed.
