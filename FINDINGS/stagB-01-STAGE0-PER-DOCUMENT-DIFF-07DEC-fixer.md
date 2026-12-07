# stagB-01 — Stage 0 per-document share5 diff against RANKING-BASELINE.csv

Join is 1:1 on all 244 rows; `416_many_tiny_pages` is exempt in both, so 243 are comparable.

| metric | 15 Nov | now |
|:--|--:|--:|
| mean share5 | 6.7140 | 7.6515 (+13.96 %) |
| median | 0.61 | 1.36 |
| worse / better / unchanged | — | 84 / 56 / 103 |
| delta >= 0.5 / >= 1.0 / >= 5.0 | — | 73 / 68 / 33 |
| documents at share5 < 1 | 130 | 109 |

Worst movers (before -> now): table-with-no-header-row 0.61 -> 46.58, boq-tender-bill-of-quantities
7.10 -> 41.48, very-long-single-column-table 6.87 -> 38.84, balance-sheet-and-profit-loss 6.20 -> 36.69,
price-list-2col-dense-right-aligned 2.69 -> 27.89, table-across-page-break-repeated-header 9.41 -> 33.52,
electricity-bill 16.24 -> 36.78, salary-slip-factory-wages 18.09 -> 35.15, property-tax-receipt
10.78 -> 27.45, mutual-fund-statement 12.05 -> 27.80.

Every one of the ten is a TABLE document, and the class on each is `content-present-wholly-displaced`:
the content is there and the whole block sits somewhere else. That is the shape of a vertical shift, and
one was found and bisected — see the run report and `ATTEMPTS.json` `18_displacement` 07 Dec.
