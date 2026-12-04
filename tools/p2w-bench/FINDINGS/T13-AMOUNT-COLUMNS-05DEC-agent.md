# t13_amount_columns: the upstream writer reflow clears 2 of 3, and costs nothing

05 Dec 2026 · agent, measured on the three documents · corpus-wide NOT measured

## The question

Three `.txt` regressions fail `t13_amount_columns`: `71_invoice_space_aligned_no_rules`,
`price-list-2col-dense-right-aligned`, `table-inside-two-column-page`. The verifier fix proposed
on 4 Dec clears all three and costs `price-list` its `t02_position` (88 -> 82 against a 90% bar),
and is recorded as refuted. Is there a change that clears t13 without paying that?

## The mechanism, instrumented

A `-Dp2w.dbg` dump inside `TxtWriter.appendTable`'s cell loop (`ri, ci, txt, nbase, target,
prevRight, colIn, end, colOut`) shows the guard `if (col <= end) col = end + 1` fires only on rows
where the preceding cell's text is long, and the displacement is exactly `rowFloor(k) - want[k]`:

| document | charW | firing row | deficit |
|:--|--:|:--|--:|
| `table-inside-two-column-page` | 5.4 | `ri=5 ci=1 "0.10"` nbase 75, target 79, prevRight 365.56 | 1 column |
| `71_invoice_space_aligned_no_rules` | 5.4 | `ri=6`: `"Havells"` pulls to 51, `"8"` to 59, `"2,860.00"` nbase 60 target 68, end(prev) 60 | 1 column |
| `price-list-2col-dense-right-aligned` | 4.8 | `ri=7 ci=2 "2,759.15"` nbase 54 target 62, end(prev) 57 | 4-10 columns |

## The change: pull the label left, do not push the figure right

`appendTable`'s row loop collects the line's cells into arrays and calls a new `placeRow()`,
which runs the writer's old forward rule verbatim and then, for any NUMERIC cell the separator
displaced, takes the deficit out of the cells BEFORE it - last first, each as far as its own
separator floor allows, skipping numeric cells (a figure's column is not padding), and applying
the pull only if the line can give the whole deficit, so a row never drifts for a fix it does not
get. Three fixed-point passes. Helpers: `placeRow`, `rowFloor`, `forwardRow`.

## Measured, three documents, engine rebuilt and `.txt` re-converted

| document | before | after | `t02_position` |
|:--|:--|:--|:--|
| `71_invoice_space_aligned_no_rules` | 9/10, FAIL t13 | 10/10 PASS | held |
| `table-inside-two-column-page` | 9/10, FAIL t13 | 10/10 PASS | held |
| `price-list-2col-dense-right-aligned` | 9/10, FAIL t13 | 9/10, still FAIL t13 (`source=4 txt=1`) | **held** - t13 is the only failing check |

So: two of three cleared, the third unchanged rather than made worse, and the `t02_position` cost
that refuted the verifier patch is not paid.

## What is NOT claimed

* No corpus-wide before/after. `TxtWriter.java` is in `DOCX_EXCLUDES`, so `corpus-slice.py`
  reported DONE in 1 s without converting anything, and forcing the reconvert blew the call
  limit. There is no measurement of newly clean / newly failing / unchanged across the 244.
* `placeRow` changes leading-space counts on any row where a figure was displaced, which is
  exactly what `t02_position` scores. Three documents say it survives; 241 are untested.

## What would falsify it

A full 244-document reconvert on the patched engine followed by `restamp_txt.py --run --report`
showing ANY document newly failing any check, or `price-list`'s `t02_position` dropping off PASS.

## Next run, first move

Apply this patch, run the full reconvert (four slices), and `restamp_txt.py --run --report`. If it
is clean, that is the last three `.txt` regressions gone and the gate's `.txt` leg green.
