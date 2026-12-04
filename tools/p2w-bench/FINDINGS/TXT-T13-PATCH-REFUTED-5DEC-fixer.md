# A t13_amount_columns patch was built, measured and REFUTED - do not apply it

**Run:** 05 Dec 2026, fixer slot 01:58 IST. Patch kept beside this file as
`TXT-T13-PATCH-REFUTED-5DEC-fixer.patch` (95 lines, `TxtWriter.java` only, generated with
`diff -u TxtWriter.java.orig TxtWriter.java.fix1`).

## What it does

`TxtWriter.java:802`, `if (col <= end) col = end + 1;`, guarantees one space between two cells by
pushing the second one right. On a dense or space-aligned table the preceding cell's `.txt` text is
wider than the page drew it (the ruler is 0.6 em; these faces are 0.42-0.5), so the push lands on ONE
row of an amount column and not its neighbours. The figure then ends a column or two right of the rest
of its column and the column stops being a column - which is `t13_amount_columns`.

The patch makes the displacement a property of the **column** instead of the row it fired on: the row
loop records, per column, the end position any guard-displaced cell ended up occupying, and
`appendTable` raises `endCol[ci]` to the widest of those and rewrites the table, up to
`TABLE_EDGE_PASSES = 3`. The guard itself is untouched, so 71's welding
(`"Havells 82,860.00"` where the page drew `8` and `2,860.00`) is still prevented.

## Why it was refuted

| document | before | after |
|---|---|---|
| `71_invoice_space_aligned_no_rules` | 10/12, 9 passed, FAIL t13 | 10/12, 10 passed, **PASS** |
| `table-inside-two-column-page` | 10/12, 9 passed, FAIL t13 | 10/12, 10 passed, **PASS** |
| `price-list-2col-dense-right-aligned` | 10/12, 9 passed, FAIL t13 | 10/12, 9 passed, **FAIL t02_position** (88 -> 82) |

It buys `t13` with `t02`. On the dense price list the overrun is large, so raising the whole column
moves every amount ~10 columns right of where the page drew it, and `t02`'s tolerance is
`max(POS_TOLERANCE, POS_DRIFT * col)`. Three documents traded for one, and the one it costs is a
document that was clean at baseline. **Not applied.**

## What the next attempt should try instead

Shrink the preceding cell's padding rather than push the figure right. The current structure cannot do
that because `end` is already committed when the figure is placed - the fix is upstream of the guard, in
where the preceding cell's width is computed, and it needs its own before/after on the same three
documents plus `t02` on the dense price list.

`cellPartRight()` (`TxtWriter.java:872`) already carries the page's own per-cell right edge and is used
in the column-measuring pass; it is the `target` in the row pass and is then overridden by the guard.
That override is the thing to attack.
