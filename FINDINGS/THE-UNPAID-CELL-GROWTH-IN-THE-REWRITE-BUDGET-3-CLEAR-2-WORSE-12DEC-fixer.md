# The unpaid cell growth, paid into the rewrite's budget: 3 refusals clear and the gate refuses the arm

**12 Dec 2026 · fixer slot 16:00 IST · STAGE A · `[page-count]` · attempt on
`page-count:320_balance_sheet_statutory` (4 of 5)**

## What the numbers were, read from the tools before anything changed

```
gverify.py --report : 244 verified | 13 pass every check offered | 211 fail | 20 refused (page count)
gverify.py --matrix : LibreOffice 66 of 224 pass | Google 13 of 224 | both halves on 30b5fab92ee3657c
pagecount.py        : Google refused 20, LibreOffice refused 7, refused by both 4, Google-only 16
pending.py          : PENDING (242), 212 closeable by a patch
```

## The mechanism, and the arm

The 12 Dec fixer finding measured `320_balance_sheet_statutory` with `-Dp2w.debugBudget=1`: the
AUTOPAGE rewrite fires, lands the page at `autoTw 15809` against a `16836` budget - 1027 twips of
slack - and Google still answers a second sheet, because the page carries `cellGrow 3507` of table
growth that the rewrite's own height sum never sees (`gave 199` was all the last gap could pay).

The rewrite's guard was being handed `pageBudgetTw - overheadTw` and **not** the growth the page
carries and the model never charges. The arm subtracts it:

```java
ctx.budgetTw = Math.max(1, pageBudgetTw - overheadTw - cellUnpaidTw);
```

One line, inside a branch that is only entered when the page's Google height already overruns the
paper by that unpaid growth, so a page that fits today is not touched by a byte.

## Measured, both legs, before and after

The 13 Google-refused documents whose bytes the arm changes were measured **through Drive**
(`gmeasure.py --drive`, upload → copy to a Google Doc → export PDF → count pages), not argued about:

| document | source | Google before | Google after |
|:--|--:|--:|--:|
| `341_shipping_manifest` | 1 | 2 | **1** |
| `390_wide_data_appendix` | 1 | 2 | **1** |
| `041122-Account_Opening_Form` | 9 | 14 | 14 |
| `Account_Opening_Form_Fillable_filled` | 9 | 14 | 14 |
| `Prakashan_Print_Fidelity_Handbook` | 10 | 19 | 19 |
| `59_landscape_mixed_portrait` | 2 | 3 | 3 |
| `300_prescription_rx`, `360_restaurant_menu`, `bus-timetable-station-left-times-right`,
  `newsletter-3col-header-footer`, `price-list-2col-dense-right-aligned`,
  `price-list-right-aligned-amounts` | 1 | 2 | 2 |
| `320_balance_sheet_statutory` | 1 | 2 | 2 |

**Google refused 20 -> 18, nothing worse.** LibreOffice, all 244 rendered with `soffice`:
`newsletter-3col-header-footer` 2 -> 1 (source 1), nothing else moved, **LO refused 7 -> 6**.
30 of 244 documents changed bytes.

## Why it could not land

Full-corpus measurement (`gate.py --budget 240`, four passes, 243 documents, `OK: no regressions
against baseline`) and then the commit gate:

```
  docx: 2 REGRESSION(S)
    75_merged_header_cell_three_columns          12.26 -> 15.64   share@5 up
    25_signature_block_underscores_txtpos         2.05 ->  4.44   share@5 up
  02_stamp_rotated_15deg_upleft: w:before-any 82 now, the mark has 81
  22_invoice_four_columns_txtpos: w:before-any 70 now, the mark has 69
  333_datasheet_spec_tables: w:before-any 140 now, the mark has 139
  72_bank_statement_no_rules_right_amounts: w:before-any 99 now, the mark has 98
  salary-slip-corporate: w:before-any 136 now, the mark has 135
  REFUSED.
```

The arm buys three refusals with layout on two portrait table pages. That is a trade, and the rule
is that no document gets worse for any reason. Engine reverted to `30b5fab92ee3657c`, the store
rebuilt on it, `RANKING.csv`/`CENSUS` restored from the commit that measured this engine, and
`regress.py --check` prints PASS.

## What the next arm must answer

The two victims and the two winners do not separate on the quantity the arm uses:

| document | verdict | pinned growth | cell growth | written+extra vs budget |
|:--|:--|--:|--:|:--|
| `341_shipping_manifest` | cleared | 1300 | 3450 | 12257 vs 11904 (landscape) |
| `390_wide_data_appendix` | cleared | 1311 | 2280 | 11954 vs 11904 (landscape) |
| `75_merged_header_cell_three_columns` | **worse** | 1189 | 1657 | 17547 vs 16836 |
| `25_signature_block_underscores_txtpos` | **worse** | 1649 | 2034 | 19737 vs 16836 |
| `newsletter-3col-header-footer` | cleared (LO) | 533 | 587 | 19791 vs 16836 |

Both winners are on a 11904-twip (595 pt) landscape sheet; both victims are on the 16836-twip A4
sheet with a larger overrun. A scope on "the overrun the unpaid growth causes is the page's whole
overrun" would keep the winners and drop `25_signature` (2901 twips over) but not `75_merged`
(711). The honest next question is not a threshold: it is whether the squeeze the extra budget
triggers is the right repair at all for a page whose overrun is a `cantSplit` row, which cannot be
paid by shortening a line inside it.

## What would prove this wrong

A measurement in which the same arm clears `341` and `390` **and** leaves both `75_merged` and
`25_signature` at their share@5 - that would say the regressions are the squeeze and not the budget.
