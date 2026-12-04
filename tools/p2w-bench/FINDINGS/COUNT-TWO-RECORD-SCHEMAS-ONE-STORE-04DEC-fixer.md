# THE CLEAN COUNT WAS SHORT BY 14 DOCUMENTS — TWO RECORD SCHEMAS, ONE STORE

**Date:** 04 Dec 2026 (fixer, attempt 2)
**Instrument:** `report.py` (headline clean count, distance-to-clean) and `charter.py` (the three
lines every run reads first).
**Outcome:** KEPT. Measured before and after.

## The defect

`benchmarks/gverify/` holds 244 per-document Google verdicts. They are written in **two schemas**:

| | current | older |
|---|---|---|
| document key | `"name"` | `"document"` |
| verdict | `"status": "ok"` | `"ok": true` / `false` |
| check set | `"checks": "<size>-<mtime>"` | `"checks": {…42 entries…}` |
| records | 195 | 49 |

Both hold the same thing — `passed`, `total`, a `failed` list and the engine — and both were
produced by the same round trip through Google Docs.

Every count in `report.py` and `charter.py` tested `rec.get("status") != "ok"` and `continue`d. The
49 older records have no `status` key at all, so all 49 were skipped. **14 of them have an empty
`failed` list**, which is the definition of clean.

Consequences, both in the direction that hides work already done:

- The headline read **57** documents clean where the store holds **71**.
- The distance-to-clean table (the "1 check from clean" line that picks the cheapest work on the
  board) was short by the same records: 30 documents, printed against 34 real.
- `charter.py` was worse: it counted the 49 as **refused**, so the line every run reads first said
  `57 clean of 187 scored` when the store held `71 clean of 236 scored`.

## The fix

One predicate, `_scored(rec)` in `report.py`, used at all four gates (headline, distance-to-clean,
the per-total histogram, the full-set count). The test is **"was this document scored"**, not
"which key names it":

```python
if rec.get("status") == "page_count_refused": return False
return isinstance(rec.get("failed"), list)
```

A refused record is not scored (page count did not match, nothing to compare). A record with no
`failed` list is not scored either — SKIPPED on a rate limit is never a PASS.

`charter.py` gets the same test, and `charter.py --write` rewrote the three lines in
`FIXER-BRIEF.md`.

## Measured, before and after

| | before | after |
|---|---:|---:|
| `report.py` — documents clean in Google | 57 | **71** |
| `report.py` — 1 check from clean | 30 | **34** |
| `charter.py` — the charter lines | `57 clean of 187 scored` | **`71 clean of 236 scored`** |
| `charter.py --check` | exit 1, disagrees with the store | **exit 0, agrees** |
| `report.py` self-check | 1 disagreement | **every field agrees with its second source** |

The +14 is a **counting** fix, not 14 documents becoming clean. Nothing in the engine changed, no
document was re-measured, and no `.docx` or `.txt` byte moved.

## How the number was verified independently

Counted straight off the store, without the instrument, in a separate script:

```
total records: 244
records with no 'name' key: 49   (all 49 carry 'document')
  of those, failed empty: 14
status=="ok": 187, clean among them: 57
not page_count_refused: 236, clean among them: 71
```

71 = 68 clean on older engines + 3 that this run made clean on the current engine — which is the
same arithmetic `report.py` prints in its own "Fixed — Google" row (`3 of the 4 re-measured on this
engine; 68 of the 232 still on an older engine were clean`). The two rows now reconcile; before
this fix they could not.

## What this does not prove

- It says nothing about whether those 14 documents are right. It says they pass every check they
  were offered, on the engine they were measured with — 13 of the 71 carry a full 47-check verdict,
  and the rest were scored against smaller sets. `report.py` prints that qualifier on the next row.
- The Google leg is only 4 documents deep on the current engine. That is why "Check-instances
  passing" now reads `177 of 178 on 4 documents` rather than `9650 of 10283 on 236`: an engine
  change invalidates the Google attribution for every document not re-measured, and this run
  re-measured four. The :20 gverify cron closes that gap; the number is honest, not broken.
