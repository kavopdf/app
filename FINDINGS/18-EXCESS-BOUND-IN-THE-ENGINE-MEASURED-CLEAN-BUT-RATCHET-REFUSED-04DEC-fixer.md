# 18_displacement — the excess bound implemented in the engine: one document clean in Google, and the ratchet refused the corpus

**Run:** fixer, 04 Dec 2026, slot 06:22. **Class:** `18_displacement`, carrying the previous run's arm.
**Engine built and measured:** tree `98f5a4fa0313fdc0`. **Every Google number below is a Drive export.**

## What was built

The rule the 04:59 run specified, implemented in `DocxWriter.table()` (main row loop, the
`w:trHeight ... w:hRule="atLeast"` write) and saved as `18-EXCESS-BOUND-PATCH-04DEC-fixer.patch`:

* per table, the **short rung** is the lowest `w:trHeight` any eligible row has written so far;
* an eligible row is one the pitch binds (`pitchBinds`), with foot room, not cut at the paper edge
  (`rowCapTw <= 0`), on an unsqueezed page (`ctx.squeeze == 1f`);
* a row declared above the short rung adds its excess to a running total; once **4** such rows exist
  and the total passes **120 twips (6 pt)**, that row is declared one rung (5 tw) lower and the rung
  is credited back to the total.

Constants: `ROW_EXCESS_BUDGET_TW = 120`, `ROW_RUNG_DOWN_TW = 5`, `ROW_EXCESS_MIN_ROWS = 4`.

## Measured: the document this arm was written for

`table-with-no-header-row` — the engine's own output now declares 365 tw on exactly rows 17, 19, 22
and 24 and 350/370 elsewhere, which is **arm B of the 04:59 measurement reproduced by the engine**
(that run set those four rows to 365 by hand in the XML and got 47/47).

```
bash tools/p2w-bench/probe-docx.sh table-with-no-header-row --docx <built>.docx
  GOOGLE   47/47 PASS        (control on the unpatched engine: 46/47, n_out 28)
```

One attempt at the budget the brief states (1.5 pt = 30 tw) charged 7 of the 10 tall rows - the
shape of arm A, which that run measured as *worse* (n_out 28 -> 64). The budget was raised to 6 pt to
reproduce arm B's four rows; the number is a knob and the finding is that the budget, not the idea,
decides whether this construct helps or hurts.

A second finding, from the engine's own guard: a floor of "never below `rowLineTw`" makes the rule
**never fire** on this document, because a pitch-bound row's `rowLineTw` is its own content and the
charge would go under it. The hand arm did exactly that and measured clean, so the content floor is
what the measurement contradicts, not what it supports.

## What the corpus said, and why nothing is committed

Full corpus re-scored on the patched engine, 243/243 (`score-slice.py` x5, `rank.py`):
`measure_gate.py` READY, `STATE.json` verdict "OK: no regressions against baseline". The commit gate
then refused on four rows:

| document | share@5 | other columns |
|:--|:--|:--|
| `600_reviewed_invoice_with_annotations` | 51.25 -> 51.30 | share2 58.40 -> 58.28, share3 55.86 -> 55.76 |
| `23_timetable_grid_txtpos` | 5.58 -> 6.92 | share10 5.00 -> 4.98, problem class changed |
| `77_arabic_rtl_document` | 11.57 -> 16.49 | p90 15.36 -> 18.72, **max_pt 18.72 -> 50.40** |
| `416_many_tiny_pages` | 0.00 -> unmeasured | exempt by design; the exemption could not be re-applied to an "unmeasured" row |

Three of the four are flat or better on share@5 and worse by hundredths on a neighbouring share; the
one real cost is `77_arabic_rtl_document`'s `max_pt` 18.72 -> 50.40 - one line 50 pt out on a document
that also gained 4.9 pt of share@5. That is a trade, and non-negotiable 3 does not accept a trade.

**Not landed.** The patch, the constants, the exact Google result and the four-row blast radius are
here so the next run re-applies the arm and settles `77_arabic` rather than re-deriving the rule. The
open question is whether `77_arabic`'s max_pt is the rule or the re-measure: the control was not
re-scored in this slot, and `p2w.py` has no per-document re-measure flag, so the control needs a
`--force` pass on a slot with the time to run it.
