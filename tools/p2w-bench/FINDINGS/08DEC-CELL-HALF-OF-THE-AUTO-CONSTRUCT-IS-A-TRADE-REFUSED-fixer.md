# The same construct inside a table cell is a TRADE: +5 documents in Google, −5 in LibreOffice

**08 Dec 2026 · fixer run 13:57 · attempt 2, on the cell paragraph · REFUSED**

## What was tried, and why it was worth trying

Attempt 1 (`6fc88ecea`) applies the auto line box to **flow** lines only. The cell paragraphs keep
the hairline: `spacing(..., autoCellBoxes(), false)` at `DocxWriter.java:7795` and `:8085`, and
`autoCellBoxes()` is false unless the document-wide `-Dp2w.lineRule=auto` is set. So a table cell has
the same defect a flow line had, and the top five `[regression]` rows are all table documents.

The change: the two cell call sites read `autoCellBoxes() || ctx.autoPage` (`autoPageNow` for
`cellParaXml`, which has no `Ctx`). One page, one construct, same geometric test.

## Google: it works, and better than attempt 1

| document | HEAD | flow-only (`6fc88ecea`) | **flow + cells** |
|:--|--:|--:|--:|
| `365_recipe_card` | 34/42, 2 pages | 34/42, 2 pages | **39/42** |
| `79_inr_indian_digit_grouping_table` | refused | 36/42 | **40/42** |
| `33_sans_nondefault_body` | refused | 36/42 | **40/42** |
| `10_stamp_as_image` | refused | — | **40/42** |
| `35_four_typefaces_one_page` | refused | 36/42 | **39/42** |

Five documents, five improvements, and it reaches the table family the flow half could not.

## LibreOffice: it is a trade, and the gate refuses trades

`rank.py`, full corpus, 244 converted / 243 scored:

```
39_small_caps_letter_spacing          0.70 -> 57.37
price-list-right-aligned-amounts     12.37 -> 68.50
checkbox-mixed-07                     0.00 -> 54.82
checkbox-ticked-06                    1.02 -> 52.62
price-list-2col-dense-right-aligned  27.89 -> 72.27
```

Five documents destroyed, by 50-57 share points each. `regress.py --check` refuses; `rank.py` prints
`do not commit - the table got worse and the gate will refuse it`.

## Why the flow transform is neutral and the cell transform is not

The auto transform is neutral **because** it preserves `before + line`:

```
before' = before + line - 1.15 em      and LibreOffice lays   before' + 1.15 em = before + line
```

That identity holds only where the reader lays the line box at `1.15 em`. In a table cell the box is
not the only term: the row's height is derived from the cell's content (`paraBoxTw`, `rowTw`,
`flowTwOf`), and the row is then declared as `w:trHeight`. Changing the cell's line construct changes
the box the engine MEASURES the row from, so the row height moves, and in LibreOffice the row moves
with it. The flow path has no such coupling — its advance is the only thing the box feeds.

So the flow half is a fix and the cell half is a trade. **The revert is the correct outcome**, and
the finding is the boundary: the construct is safe where the box is the whole advance, and unsafe
where the box is an input to a derived height.

## What this leaves for the next attempt on the table family

The lever is not the cell's line box but the **row height the engine derives from it**. A cell-half
attempt should either

* compute `rowTw` from the exact model while emitting the auto construct (so the row is declared from
  the hairline height and only the reader's advance changes), or
* prove that `w:trHeight` is what LibreOffice actually honours in the cell path, and change that
  instead.

Both are one measurement away and neither was tried here.

## State of the tree

Reverted to `6fc88ecea`. `regress.py --check` PASS, both formats, no document worse. The flow half
stays landed; the cell half is not in the tree.
