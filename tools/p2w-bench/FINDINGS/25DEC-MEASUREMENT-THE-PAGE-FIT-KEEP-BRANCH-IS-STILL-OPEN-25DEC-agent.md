# defect-group-big:measurement — is the page-fit keep branch still open after 697cd21c3?

Read-only examination of `/scratch/work/CS` at HEAD `a7af76f2b`. Numbers are read from the
committed files named beside them.

## 1. The decision path (current HEAD)

- `tools/p2w-bench/corpus-convert.py:598` — the only gate:
  `if (_m or _r or _f) and _keep and _fit_costs(_keep, docx): shutil.copy(_keep, docx)`
  i.e. the fit that `_pf.fit_docx(docx)` (:597) just applied is undone **only** when
  `_fit_costs` returns True.
- `:643` `_fit_costs(unfitted, fitted)`; `:657-658` `a = _share5(unfitted)`, `b = _share5(fitted)`.
- **`:659-671` is the branch that keeps an unmeasurable fit**: `if a is None or b is None:` →
  stderr line → `return False` ("keep the fit").
- `:672-673` `if b <= a + 0.05: return False` — a *second* keep branch, not covered by the log.
- `:674-679` the `page-fit-restore-cost.json` exception table (currently `"documents": {}`,
  the table's own `_history` records the entry for this document being added 19 Dec and removed
  20 Dec on a measurement).
- `:611-616` `_share5` returns `None` when the source PDF is not beside the corpus
  (`/scratch/work/p2w/corpus/<name>.pdf`) — before any render, and before the retry loop.
- `:617-640` the render: `for _try in (1, 2): r = _p2w.measure_doc(pdf, docx)` … `return None`;
  `:639-640` `except Exception: return None`.
- `benchmarks/p2w.py:934-942` `conv()` → `soffice_pdf([dx], od, deadline=time.time()+280)`;
  `:1481` `if not rp: return dict(doc=…, error="no render")` → no `share5` key → `None`.
- `:592-596` `_keep` is a temp copy of the writer's bytes; if the copy fails, `_keep is None`
  and `:598` short-circuits — the fit is kept with **no line in any log**.

## 2. What 697cd21c3 does and does not close

Closes: one transient "no render" per `_share5` call (two attempts) and adds the stderr line
`:664-670`. Measured by the author: warning fired on no document over a full 244-document pass.

Leaves open:

1. two attempts can both return `None` → still `return False` (keep). Probability reduced, the
   decision is still taken by a live render.
2. an **exception** from `measure_doc` on attempt 1 leaves the `for` loop and lands on
   `:639-640` `return None` — the retry is bypassed. The retry only covers "returned a dict
   without `share5`".
3. `:615-616` no source PDF → `None` before the loop (intended for user documents; not for the
   corpus).
4. `:598` `_keep is None` → fit kept, silent, untouched.
5. `:672-673` equal scores → fit kept, silent, untouched (the new line does not fire).
6. Cost: worst case 4 renders × 280 s inside one conversion worker, unbounded by the 280 s
   `ConvertAll` timeout at `:466`.

## 3. The evidence

Two byte states, and they are exactly the gate's two outcomes:
`fit_docx` on the writer's bytes `52181ee5` (trHeight 360) gives `dab66ccb` (trHeight 352,
`before` 179) — `FINDINGS/25DEC-defeA-25-defeB-25-TWO-AGENT-READS…-agent.md:13-15`.
`52181ee5` = fit restored, `dab66ccb` = fit kept.

The store's `docxml` is the hash of the bytes actually measured: `gverify.py:270-297`
(`_docxml_sha`, default `OUT/<name>.docx`), written at `:825` / `:859`; `gcheck.py:174-179`.

History of `benchmarks/gverify/table-across-page-break-repeated-header.json` in git:

- 16 Dec → 25 Dec, 109 records, **51 docxml flips**;
- 20 Dec 06:59 → 25 Dec 04:05, **50 consecutive records alternating between exactly two
  hashes**, across **8 engine stamps** (a252139c, 52aee07e, bd92cc90, a2859838, 64b0ff96,
  f4e0d0b3, ded5e02b, f909929b);
- the alternation is one-for-one with the score: restored = **44/47** failing
  `18_displacement`, `44_header_footer`, `59_shape_anchor`; kept = **45/47** failing
  `18_displacement`, `44_header_footer`;
- the pair changes at 22 Dec 19:21 (`d677f6a8`/`20c50434` → `52181ee5`/`dab66ccb`, engine
  `64b0ff96`) and the alternation continues unbroken.

A perfect alternation over 50 measurements and 8 engines is not a rare 280 s render timeout on
a 3-page document. The "five times in two days" figure in the ledger understates it, and the
timeout story in the patch comment (`:625-632`) does not fit the regularity. What is certain
from the numbers: the deterministic measurement (`page-fit-restore-cost.json` `_history`:
pixel_with_fit 32.4, pixel_without_fit 0.54 — a 31.86 gap against a 0.05 tolerance) always
gives "restore", so the kept state can only come from one of the three keep branches above.
Which one is **not established**: nothing logged it before 697cd21c3, and the one instrumented
run fired on no document.

## 4. Bounded patch that makes two consecutive conversions identical

Record the decision against the writer's bytes instead of re-deriving it from a live render
(≈10 lines in `_fit_costs`, no engine change):

    _DECISIONS = os.path.join(HERE, "page-fit-decision.json")
    def _docxml_key(docx):                    # sha256 of word/document.xml
    def _fit_costs(unfitted, fitted):
        key = _docxml_key(unfitted)           # the writer's bytes, not the fitted ones
        rec = json.load(open(_DECISIONS)) if exists else {}
        if key in rec: return bool(rec[key]["costs"])
        ... measure a, b as now ...
        if a is None or b is None: stderr line; return False   # nothing recorded
        costs = (not (b <= a + 0.05)) and key-not-in-restore-cost-table
        rec[key] = {"costs": costs, "doc": basename, "a": a, "b": b}; write
        return costs

plus two one-liners: put each attempt of the `:633` loop in its own `try/except` so an
exception gets its second attempt, and write the stderr line when `_keep is None` at `:598`.

Proof measurement: convert that one document twice into two fresh directories and compare
`sha256(word/document.xml)` — both must be `52181ee5e9a6c536…` (the recorded decision), not one
of each; then repeat with the corpus PDF renamed so `_share5` returns `None` at `:615` — the
docx must still be `52181ee5e9a6c536…` and the stderr line must not fire, because the decision
now comes from the record and not from a render.
