# THE IN-COLUMN CHARGE IS WHERE `googleExtraTw` OVER-COUNTS

**16 Dec 2026, agent investigation on engine `7cef7b3b4a2da27c`. Code reading, no build, no commit.**

The fixer slot this run measured that `exact + extra` equals Google's laid height on the nine
page-count refusals and fails on documents Google renders as one page - the two largest per-line
excesses in the twelve-document sample (361_product_catalogue_grid 169.8 tw/line, 62_two_col_newsletter
_pull_quote 196.5 tw/line) are both ONE page in Google.

## Where the charge is made, and what it charges

| site | enclosing method | paragraph kind | does Google re-lay it? |
|---|---|---|---|
| `DocxWriter.java:5887` | `flowRow` (`:5652`) | tab-stop / band row paragraph | yes for page flow; **no** when it is a cell of the columns table |
| `DocxWriter.java:6851` | `flowFromBox` (`:6549`) | flow paragraph | same |

Neither site writes a table-cell paragraph (`cellParaXml`), an anchor-only paragraph (`anchorBox`
returns at `:6673`, `:6707`, `:6801`) or a `w:line="1" exact` carrier (`:4293`).

## The arithmetic

    real     = max(4, size * GOOGLE_LINE_EM) = size * 1.18 pt     (:192, :6196)
    hairline = min(0.069 * size, 0.6485) pt                        (:6211, :226)
    excess   = round((real - hairline) * 20) twips                 (:6197)

8.5 pt -> 189 tw, 10 pt -> 223 tw, 12 pt -> 270 tw (189 checks out against the file's own worked
example at `:9907`).

## Real on page flow, artefact inside a column

* `:185-187` and `:290-292`: Google does not implement `lineRule="exact"`, so a flow line written
  `w:before=pitch + w:line=hairline` is laid by Google at `pitch + 1.18 em`. The charge is exactly
  that difference - **real**, and it is why the identity holds on the nine refusals.
* `:4319-4321`: a columns page is written as a fixed-geometry layout table with
  `w:trHeight w:hRule="exact"`, `rowTw = max(cellTw)`, and `:4316-4318` says in the file's own words
  "the height of the cell's content IS this sum - **the renderer has no line-box of its own to add to
  it**." A 1.18 em per-line charge has nothing to attach to there.
* The in-cell growth is already charged, separately and deliberately: `cellGrowTw +=
  googleLineExcessTw(...)` at `:10045` and `cellExcessTw = cellLines * googleLineExcessTw(cellSz)` at
  `:10156`.
* `:1831-1839` forbids this charge entering the page-break test in so many words: "Kept apart from
  `googleExtraTw` **on purpose. A charge that entered the page-break test would rewrite pages that fit
  today** ... Measured 10 Dec: with the charge in the break test, 76_devanagari_table went from a
  share5 of 8.10 to 63.28 ... a page that Google was not refusing, rewritten." That is the same
  failure the fixer slot measured from the other side.

## The narrowest change

```java
// :5887
if (!ctx.autoPage && !ctx.inColumn) ctx.googleExtraTw += googleLineExcessTw(size);
// :6851
if (!ctx.autoPage && !ctx.inColumn) ctx.googleExtraTw += googleLineExcessTw(b.size);
```

`ctx.inColumn` is set at `:4236` and cleared at `:4298`; it is the same paragraph-level condition the
neighbouring rules already use (`:5710`, `:6705`, `:5763`). Both sites must change: 62's column text
goes through `flowFromBox` (`:6851`), 361's catalogue rows through `flowRow` (`:5887`).

## Second artefact, independent of Google

`spacing()` is called with `autoFlowLines() || ctx.autoPage` (`:5894`, `:6853`) but the charge tests
only `ctx.autoPage`. Under `auto` the paragraph is `w:line="240" w:lineRule="auto"` and the model
already charges the reader's line height, so the true difference is `1.18*size - 12 pt` - **negative
below 10.2 pt**. In that mode the charge has the wrong sign.

## Stale line numbers that hid the sites

`:2245-2246` says the gates are at "line ~5133" and the auto emission at "line ~5140". They are at
**5887 / 6851** and **5894 / 6853**. A grep for the quoted numbers finds nothing.

## Caveat

No Google render of an `hRule="exact"` layout-table row exists in the file, and `:9811` says the
opposite for the `hRule="atLeast"` path ("Google does not honour w:trHeight as a floor: it lays the row
at the height of the cell's own content"). The artefact claim rests on `:4316-4318`, the double charge
at `:10045`/`:10156`, the design rule at `:1831-1839`, and this run's page counts for 361 and 62. The
decisive confirmation is a live Google render of 361 and 62 comparing laid height against
`written + extra`.
