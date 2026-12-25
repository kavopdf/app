# 25 Dec — `defect-group-big:measurement`, attempt 9 of 10 — the retry in `_share5` is bypassed by an exception on attempt 1

**Row:** `defect-group-big:measurement` (8 attempts at the start of this run -> 9).
**Landed:** `tools/p2w-bench/corpus-convert.py`, `_share5()` — each attempt is guarded, not the loop.

## The defect, measured

`_share5` retries a render that came back without `share5`:

    for _try in (1, 2):
        r = _p2w.measure_doc(pdf, docx)
        v = r.get("share5")
        if v is not None:
            return float(v)
    return None

but the whole body sits inside `try: ... except Exception: return None` (the function's own
`:620` / `:643-644`). An **exception** from `measure_doc` on attempt 1 therefore leaves the loop
and lands on `except Exception: return None` — attempt 2 is never made — and `_fit_costs` turns
that None into `False` = "keep the fit", which is a different document from the one a measured
answer gives.

Measured with `measure_doc` stubbed (same .docx, same PDF, both trees):

    HEAD      raise-once        -> share5=None   measure_doc calls=1
    HEAD      no-share5 then ok -> share5=5.0    measure_doc calls=2
    PATCHED   raise-once        -> share5=5.0    measure_doc calls=2
    PATCHED   no-share5 then ok -> share5=5.0    measure_doc calls=2

The retry only ever covered the second failure shape. This was named by the read-only audit
`FINDINGS/25DEC-MEASUREMENT-THE-PAGE-FIT-KEEP-BRANCH-IS-STILL-OPEN-25DEC-agent.md` §2.2.

## The change

    for _try in (1, 2):
        try:
            r = _p2w.measure_doc(pdf, docx)
        except Exception:
            continue
        v = r.get("share5") if isinstance(r, dict) else None
        if v is not None:
            return float(v)
    return None

No engine change, no document byte moves (`_fit_costs` returns the recorded decision for the 6
documents it has one for, and the other 238 never call it). `regress.py --check` PASS.

## What is left on this row (not attempted here)

* `_keep is None` at `:598` still keeps the fit with no line in any log.
* `_pf_record` skips a key already in memory ("first measurement wins") but `_pf_decisions` loads
  every line and the **last** wins (`:683`) — duplicate lines from parallel workers resolve
  backwards.
* Which of the three keep branches fires on the alternating runs is still not established.
