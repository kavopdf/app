# Two sub-agent reads, 25 Dec: the arm converter against the store, and the gate's own accounting

Fixer slot 09:57 IST. Two agents deployed (`defeA-25`, `defeB-25`), both returned inside the run,
neither edited a file.

## defeA-25 - is `variant-convert.py` the product on all 244?

Verdict: **yes with a clean output directory, and the 244/244 is one measurement-flip wide.**

* the two paths are equivalent: `variant-convert.py:98,108,113-115` = `corpus-convert.py:1078-1082`
  (carriers, baselines, page_fit, rowgap, linebox); with no `P2W_PROPS` the JVM argv is the same;
* the 8 twips in the 09:36 attempt-3 reading are `_page_fit`: `fit_docx` on the product bytes
  (`52181ee5`, `trHeight` 360) gives `dab66ccb` (`trHeight` 352, `before` 179) - so attempt 3's
  labels were inverted (352 = fit kept, 360 = fit restored);
* **the product's own store `docxml` for that document flips**: 24 Dec 02:03 `52181ee5` -> 06:07
  `dab66ccb` -> 08:58 `52181ee5` -> 25 Dec 03:01 `dab66ccb` -> 04:05 `52181ee5`, with no commit
  touching the pass. The gate is `_fit_costs` (`corpus-convert.py:632-658`): with `"documents": {}`
  it restores the fit whenever the render succeeds and keeps the fit when `_share5` returns `None`
  (`conv` -> None on no render, `benchmarks/p2w.py:934-942`, 280 s deadline);
* a stale output directory is permanent: `variant-convert.py:36` skips existing `.docx` and
  `fit_docx` is a fixed point; the committed `tools/engine-verify/--help/` is 55 of 244 stale
  against the store.

## defeB-25 - is the gate's accounting of the 17 open frozen rows right?

| id | attempts/limit | skip.py --status | snapshot.py | verdict |
|---|---:|---|---|---|
| defect-group-big:field | 2/10 | OPEN 2/10 | open | **tally unbacked**: 2 attempts, **0** history entries under either tier key |
| defect-group-big:margin | 1/10 | printed as `defect-group:margin 1/6` | open as `defect-group-big:margin` | **id/limit mismatch** - the printed id is refused by `cmd_attempt` |
| defect-group-big:header-footer | 4/10 | OPEN 4/10 **plus a phantom `defect-group:header-footer 4/6`** | open | double-listed |
| defect-group-big:encoding | 1/10 | OPEN 1/10 | open | open by **absence** of a `state` field, not by record |
| the other 13 | agrees | agrees | agrees | - |

No row of the 17 has reached its limit (highest 8/10). Two rows cannot be worked: `defect-group-big:field`
(its files' own 24 Dec finding: the group owns no Google check) and `defect-group:txt-structure`
(.txt-only, both its documents pass every applicable .txt check).

Both of these are recorded against `defect-group-big:ledger`; the `skip.py --status` id defect was
landed this run (commit `63f8e24f8`).
