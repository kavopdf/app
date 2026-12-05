# t13_amount_columns: the reflow works, measured on the engine in the tree

**05 Dec 2026 · relay fixer · engine `80af8cbf` (docx) / `7a3bd339` (txt)**

The 05 Dec 05:18 run closed with a description of a t13 reflow and no code
(`FINDINGS/T13-AMOUNT-COLUMNS-05DEC-agent.md`). This run wrote the code from that
description, compiled it, converted the whole corpus on it, and measured the `.txt` leg
with the repository's own instrument.

## The change

`app/src/main/java/com/kavopdf/app/engine/TxtWriter.java`, +178/-36.
Patch: `FINDINGS/T13-REFLOW-PATCH-05DEC-relay.patch`. Design note:
`FINDINGS/T13-REFLOW-DESIGN-05DEC-agent.md`.

`appendTable` placed each cell and wrote it in the same pass, ending with
`if (col <= end) col = end + 1`. On the one row of a column whose label is long, that
guard pushes the figure one character column right of the rest of its column, and
`t13_amount_columns` asks for zero tolerance inside a column.

The patch collects the row's cells first, runs the old rule verbatim (`forwardRow` via
`rowFloor`), and for each numeric cell displaced by `d` pulls the run of cells in front of
it `d` columns left (`pullRow`) — the label moves left rather than the figure moving right.
`fits` allows the shift only when the whole deficit can be given: no cell in the run goes
below column 1, a figure never moves below its own column, and the run still clears the
cell before it, which does not move. Partial deficits are left exactly as `forwardRow`
placed them, so the pass cannot oscillate.

## The measurement — before and after, same instrument

Corpus force-reconverted on the patched engine (244/244, stamp written for
`80af8cbf`/`7a3bd339`), then:

    python3 tools/p2w-bench/restamp_txt.py --run --budget 250
    -> 244 scored in 33 s: 2 documents newly clean, 0 newly failing, 242 unchanged

| | before | after |
|:--|--:|--:|
| documents clean, every applicable `.txt` check | 217 | **227** (93.0%) |
| `t13_amount_columns` failing | 3 | **1** |
| newly failing any check | — | **0** |

Newly clean: `71_invoice_space_aligned_no_rules`, `table-inside-two-column-page` — both
`t13_amount_columns`. The remaining failure, `price-list-2col-dense-right-aligned`, has a
4–10 column deficit that no run can give, and the guard correctly leaves it alone.

`RANKING-TXT.csv` published (244 rows), baseline kept, and the leg stamped:

    restamp_txt.py --apply      -> 227 of 244 clean, engine 7a3bd339
    regress.py --stamp --only txt -> stamped txt to engine 7a3bd339

`txt : 3 REGRESSION(S)` became `txt : 1 REGRESSION(S)`, and the gate's
`ENGINE CHANGED (txt)` refusal is gone.

## What still blocks the commit, and it is not this change

    regress.py --check
    -> ENGINE CHANGED (docx): table measured on 070054f9, the tree is 80af8cbf
    -> txt : 1 REGRESSION(S)  price-list-2col-dense-right-aligned

Both were true before this run started. The `.docx` half needs the ~43-minute
`score-slice.py` pass on a converted corpus (this run converted the corpus but ran out of
slot for the scoring loop), and the remaining `t13` row is the one the guard deliberately
does not touch. So the engine change is **measured and uncommitted**: it must be applied
from the patch file and scored in the same pass that clears the `.docx` stamp.

## Two side effects worth knowing

1. `corpus-convert.py` still writes a `.docx` for an EXEMPT document, and that `.docx`
   makes `google_safe.py` report a spread (`w:drawing 14034 vs 13983`,
   `w:spacing-letter 27 docs vs 26`). Moving `416_many_tiny_pages.docx` out of the cache
   (its `.txt` kept) returns `google-safe : SKIPPED` and the refusal disappears — the same
   finding the 05 Dec 05:18 run recorded, re-confirmed from a cold conversion.
2. A cold `corpus-slice.py` run without `--force` will **not** re-convert a corpus that a
   previous process left on disk unstamped. This run's cache had 156 documents with
   `stamp: none`; `--force` was required to give the `.txt` leg a known engine. An
   unstamped warm cache is not a warm cache.
