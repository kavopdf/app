# 10 Dec 2026 (fixer, 13:00-13:50 IST) — the 57 refusals are not a footer line; they are pages the writer emits 600-1700 pt taller than their own sheet

Hard rule 0 put this run on the `[page-count]` class and nothing else. Two results, in the order
they were measured.

## 1. The 59 were re-measured in Google on the engine in the tree. Refusals 59 -> 57.

Every one of the 59 `page_count_refused` records in the store was stamped `7691733082f4f389`.
The engine in the tree is `6e8d25367905235e`, so **none of the 59 had ever been measured on the
engine that is shipping**. All 59 were pushed to a probe branch (`probe-10dec-1300`), uploaded to
the `KavoPDF-Verify` folder as Google Docs, exported to PDF and collected — a real Drive round trip
per document, 118 MCP calls.

```
refused 59 -> 57
13_stamp_non_english         REFUSED -> 34/42   (left the class)
text-held-twice-shadow-text  REFUSED -> 42/47   (left the class)
57 still render one extra sheet
```

That is the number `gverify.py --report` now prints: `60 verified | 0 pass every check offered |
3 fail at least one | 57 refused (page count)`.

The relay of 06:15 predicted 121 -> about 81 from the keepauto/400-twip landing. That landing did
not reach this class: on the engine that carries it, 57 of 59 are still refused. The prediction was
wrong and this is the measurement that says so.

## 2. The shape is one extra sheet, and it is not a trailing footer line

Every one of the 57 renders `N` pages where the source has `N-1`, and the extra sheet carries
**1 drawing and 0-47 words**. That reads like the footer line the 07:51 run's shave was built for.
It is not. Summing the emitted page — `w:before` + `w:line` + `w:trHeight`, exactly what
`spacingTw()` sums — against the page's own budget (`pgSz w:h` minus `pgMar w:top`):

| document | emitted page (twips) | budget | over |
|:--|--:|--:|--:|
| `07_stamp_over_table` | 50147 | 15923 | **+34224** (1711 pt) |
| `360_restaurant_menu` | 38101 | 15648 | **+22453** (1123 pt) |
| `325_demat_holdings_statement` | 29268 | 16488 | **+12780** (639 pt) |
| `363_warranty_card` | 28844 | 15934 | **+12910** (646 pt) |
| `320_balance_sheet_statutory` | 27792 | 16288 | **+11504** (575 pt) |

These are not pages that fit the model and spill one line. **The writer knows the page is over
— `writtenTw > pageBudgetTw` is true by 575 to 1711 pt — and emits it anyway**, because the squeeze
ladder has a floor it cannot go under and nothing after it closes the residue. Google answers with
a second sheet carrying whatever was left.

So the footer shave (`shaveLastGap`, `FOOTER_SHAVE_MIN_TW = 1500`) cannot close this class: it
removes at most the last paragraph's gap, which on these pages is 6078-8831 twips against an
overrun of 11504-34224. It closes the residue on a page that nearly fits; these pages are not near.

## The attempt, and what it proved wrong

The attempt was: `ctx.cellGrowTw` is accumulated by `table()` and read only inside the rewrite
block, so it never reaches the break test — add it to the rewrite trigger.

Built (`build-engine.sh`, 7 s) and run as `ConvertOne -Dp2w.debugFlow=1 320_balance_sheet_statutory`.
**No `FOOTERGAP`/`AUTOSCOPE` line printed**, so the trigger still did not fire: that page's cell
growth is not what puts it over. Reverted, tree rebuilt, engine fingerprint verified back to
`6e8d25367905235e`.

## What the next `[page-count]` run should test

The question is no longer "which gap do we shave" but **"why does the squeeze ladder stop"**. The
ladder's floor (`SQUEEZE_FLOOR`) is the thing to measure: on `07_stamp_over_table` the page is 3.1x
its budget, so a uniform scale of 0.32 would be needed and the floor forbids it. Whether a page that
far over is a squeeze problem or a *content placement* problem — the 88 paragraphs' gaps summing to
19557 twips on an 842 pt sheet means the page drew its content in far fewer, larger gaps than the
PDF did — is the measurement to take next. It is not a footer defect and no footer arm will close it.
