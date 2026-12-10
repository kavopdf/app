# 11 Dec 2026 (fixer, 22:30-23:20 UTC) — the 21 Google refusals are a table's line box, one construct clears 9 of them, and the same construct costs 44 documents on the LibreOffice leg

Hard rule 0 put this run on the `[page-count]` class and nothing else. Three builds were made, all
244 documents were converted and measured on each, and the Google side of all 21 refused documents
was taken through a real Drive round trip twice. Nothing landed: the arm that works in Google does
not survive `no document gets worse`.

## 1. The refusals were measured on the engine in the tree for the first time

At the claim the store held 21 `page_count_refused` records, all stamped `077d6e8750ab51e4`, while
the tree is `689aeca8027c0078` (`f0121d29d`, `shaveFootRow`). None of the 21 had ever been measured
on the shipping engine, so the number `21` was a claim about code the tree does not contain.

Re-measured: all 21 published as one temporary release, pulled into Drive as Google Docs, exported,
scored by `gvbatch.py`, one round trip each.

```
22 verified | 0 pass every check offered | 1 fail at least one | 21 refused (page count)
on the engine in the tree (689aeca8027c0078): google 22 of 22
```

`f0121d29d` moved none of them. `07_stamp_over_table` is 1 page (7 checks failing), so the
`shaveFootRow` arm did what its commit says; the other 21 are untouched by it.

**This is the number that decides the stage and it is now on the tree engine: Google refuses 21,
LibreOffice refuses 8. STAGE A.**

## 2. What the engine already knows and then throws away

`-Dp2w.debugFlow=1` on four of the refused documents, on the tree engine:

```
300_prescription_rx       FOOTERGAP grow=1535 gave=0    auto=16664  AUTOSCOPE box=0 cellGrow=1535 total=0
320_balance_sheet_statutory FOOTERGAP grow=3507 gave=199 auto=15809  AUTOSCOPE box=0 cellGrow=3308 total=0
301_lab_report_panel      FOOTERGAP grow=2492 gave=851  auto=15517  AUTOSCOPE box=0 cellGrow=1641 total=0
363_warranty_card         (no FOOTERGAP)                auto=16465  AUTOSCOPE box=0 cellGrow=1035 total=0
```

Every one of the 21 carries a table. The rewrite that exists to save a page from Google runs, lands
`auto` UNDER the 16836 budget, and then `AUTOSCOPE` prints `box=0 ... total=0` — because of one line:

```java
autoScopeTw = boxTw > 0 ? boxTw + Math.max(0, cellGrowTw - gaveTw) : 0;
```

`cellGrowTw` is what Google lays on the table's cell lines beyond what the writer charged
(`googleLineExcessTw` per cell line, accumulated in `table()`). Gating the whole sum on `boxTw > 0`
throws it away on every page that has no mixed-size line — which is every page in this class. So the
page is emitted 172 to 1327 twips under the model's budget, Google lays it 1035 to 3508 twips
taller, and the renderer answers with a second sheet.

## 3. The arm, and the 9 documents it clears

The rewrite already writes its BODY lines in a construct Google lays at its declared height
(`spacing(..., autoFlowLines() || ctx.autoPage, ...)`); it leaves the table's cells on the hairline.
The arm was: on the pass that rewrites a page for Google, write the cells in the auto construct too,
and stop charging the growth that construct removes.

Built (`build-engine.sh`, 7 s), 244 converted (91 s), the 21 taken through Drive again:

| document | source | HEAD | arm |
|:--|--:|--:|--:|
| `301_lab_report_panel` | 1 | 2 REFUSED | **1** |
| `320_balance_sheet_statutory` | 1 | 2 REFUSED | **1** |
| `363_warranty_card` | 1 | 2 REFUSED | **1** |
| `390_wide_data_appendix` | 1 | 2 REFUSED | **1** |
| `59_landscape_mixed_portrait` | 2 | 3 REFUSED | **2** |
| `77_arabic_rtl_document` | 1 | 2 REFUSED | **1** |
| `bus-timetable-station-left-times-right` | 1 | 2 REFUSED | **1** |
| `price-list-2col-dense-right-aligned` | 1 | 2 REFUSED | **1** |
| `price-list-right-aligned-amounts` | 1 | 2 REFUSED | **1** |

**9 of 21, Google refusals 21 → 12, no newly refused document.** The best Google result measured in
this class since the foot band.

## 4. Why it cannot land

`regress.py --check` on the full corpus: **44 REGRESSION(S)** on the LibreOffice leg, every one a
document whose page is rewritten for Google but which LibreOffice renders and scores today.

Narrowing it to the pages whose table growth is the overrun (`cellGrowTw >= FOOTER_SHAVE_MIN_TW &&
writtenTw + cellGrowTw > pageBudgetTw`) drops the regressions to 0 — and clears **0 of 21**: the nine
documents above have growth between 1035 and 3508 twips, and `writtenTw + growth` is what decides
them, not the 1500 floor.

## 5. The reason, and it is the finding

The auto construct cannot be made LibreOffice-neutral, and the arithmetic says why.

LibreOffice places a baseline inside an `exact` line box at `0.2 * box` from its top (measured in
`LINE_BASE`, seven box heights, four faces). So for a line with gap `b` above it and box `h`:

    advance  = b + h
    baseline = top + 0.8 * h

Changing the box from the hairline `0.069 em` to Google's `1.18 em` and taking `1.111 em` out of `b`
preserves the ADVANCE exactly (`b' + h' = b + h`) but moves the BASELINE by `0.8 * 1.111 em =
0.89 em` — 9.8 pt on an 11 pt cell line. Measured: 44 documents, `10_stamp_as_image` 15.76 → 19.54,
`365_recipe_card` 14.75 → 17.40.

Preserving the baseline instead (`b' = b - 0.889 em`) grows the advance by `0.222 em` a line, which
on a 30-line table is 73 pt and spills the page in LibreOffice. There is no `(b', h')` that keeps
both, because the writer has one free parameter and two constraints.

**So the next arm cannot be a construct swap on the cell.** The growth has to be paid out of the
table's own geometry — a `w:trHeight` that is declared shorter, or a cell whose line count is one
fewer — not out of the line box that places the text.

## 6. What did land

* `grefresh.py` gains `names=`: an explicit list. A run re-measuring a known set was previously
  handed the first N in sort order, which is a different set on every corpus.
* 21 Google verdicts re-measured on the tree engine and committed, replacing 21 that described code
  the tree does not contain.
* Nothing in `app/`. The engine is byte-identical to `HEAD`.

## 7. CORRECTION, written after this run's commit was rebased onto the `:20 gverify` cron

The `gverify` cron finished a full-corpus Google measurement while this run was pushing, and its
number is bigger and more honest than the one this run carried:

```
244 verified | 13 pass every check offered | 203 fail at least one | 28 refused (page count)
on the engine in the tree (689aeca8027c0078): google 244 of 244
```

**Google refuses 28, not 21.** The 21 this run measured were the 21 the store already held as
`page_count_refused`; seven more were sitting in the store as `unknown`, had never been measured on
any engine, and are refused. They are `041122-Account_Opening_Form`, `401_trifold_brochure`,
`80_gstin_pan_cin_ifsc_table`, `Account_Opening_Form_Fillable_filled`,
`Prakashan_Print_Fidelity_Handbook`, `eq-matrix-05` and `newspaper-2col-fullwidth-headline`.

The arm above was measured on the 21, and it clears 9 of those 21. It has not been measured on the
seven new ones. The class is 28 and the honest statement of this run's result is:

    Google refusals 28 -> 28. Nothing landed. The arm that clears 9 of 21 costs 44 LibreOffice
    documents and the reason is arithmetic, above.

The LibreOffice leg is BLIND on this engine: `gverify.py --matrix` prints `libreoffice 0 of 216
pairs`. The 8 LO refusals in `pending.py` were measured on an engine the tree does not contain and
must not be quoted as current. 64 of 216 documents pass every LibreOffice check, 13 of 216 on
Google.
