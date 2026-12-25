# 25 Dec — `defect-group-big:measurement`, attempt 10 of 10 — the decision record resolves a duplicate key backwards

**Row:** `defect-group-big:measurement` (9 attempts at the start of this run -> 10, the kind's limit).
**Landed:** `corpus-convert.py`, `_pf_decisions()` — first measurement wins, which is what
`_pf_record` already says it does.

## The defect, measured

`_pf_record` refuses to rewrite a key it already has ("first measurement wins", `:692`), but the
loader overwrote on every line:

    for _line in _f:
        _j = json.loads(_line)
        if _j.get("key"):
            _PF_DECISIONS[_j["key"]] = bool(_j.get("costs"))

so a key appended twice — two workers converting the same document, each caching its own empty
`_PF_DECISIONS` and both appending — resolved to the LAST line. Measured on a file with `K=True`
then `K=False`:

    HEAD     duplicate key K -> False
    PATCHED  duplicate key K -> True

The committed record (6 keys) loads identically before and after (6 keys, same values);
`regress.py --check` PASS; no engine change, no document byte moves.

## The row at its limit

This is the 10th attempt on `defect-group-big:measurement` (limit 10). Attempts 1-7 were the
page-fit decision and the measurement path; 8 committed the decision record; 9 guarded `_share5`'s
retry; 10 made the loader agree with the recorder. What is still open and unmeasured is named in
the attempt 8 finding: the `_keep is None` branch at `:598` keeps the fit with no line in any log,
and which of the three keep branches fires on the alternating runs.
