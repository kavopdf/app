# The page-delta table, and why the cell arms cannot pay it

**11 Dec 2026 · fixer slot 00:00 IST · STAGE A · `[page-count]`**

## The numbers this run started on, read from the tools

```
gverify.py --report : 244 verified | 13 pass every check offered | 208 fail | 23 refused (page count)
gverify.py --matrix : LibreOffice 66 of 221 pass | Google 13 of 221 | both halves on fd52b32025558764
pending.py          : PENDING (251) - 209 closeable by a patch, 38 blocked on a Google measurement
classpick.py        : PENDING FIRST: 56 item(s) you can close
LibreOffice refusals: 7  (benchmarks/gverify-lo/*.json, status page_count_refused)
```

Both refusal counts are above zero, so STAGE A is the only work and `[page-count]` the only row.

## The instrument STAGE A did not have

There was no command that printed the page-delta table. `gverify.py --report` prints the aggregate
only; `skip.py`, `progress.py`, `cronreport.py` and `regress.py` all *skip* a refused document
rather than print it. Every run re-derived the table with a throwaway `python3 - <<EOF`, so no two
runs' tables were the same and none was reproducible.

`tools/p2w-bench/pagecount.py` is that table, reading only the two stores and measuring nothing:

```
python3 tools/p2w-bench/pagecount.py
```

It prints, per document, source pages, Google pages, LibreOffice pages, the signed delta, the
surplus page's census, and which renderer refuses. Its own engine fingerprint comes from
`regress.engine_fingerprint("docx")` — the quantity the store is stamped with. A first draft used
`git log -1 --format=%h -- engine/` and marked all 26 rows `stale` against an engine that was
current; that is the same reader/writer mismatch `gverify.py:_engine_now()` documents.

## The table, on engine `fd52b32025558764`

| document | src | Google | LO | delta | surplus page carries |
|:--|--:|--:|--:|--:|:--|
| `041122-Account_Opening_Form` | 9 | 12 | 10 | +3 | 143w/5draw, 125w/142draw/665img, 0w/1draw/15img |
| `Account_Opening_Form_Fillable_filled` | 9 | 12 | 10 | +3 | same as above |
| `Prakashan_Print_Fidelity_Handbook` | 10 | 13 | 10 | +3 | 365w/14draw/11img, 135w/16draw/19img, 35w/12draw/22img |
| `59_landscape_mixed_portrait` | 2 | 3 | 2 | +1 | 14w/1draw |
| `300_prescription_rx` | 1 | 2 | 1 | +1 | 23w/1draw/1img |
| `320_balance_sheet_statutory` | 1 | 2 | 1 | +1 | 39w/1draw |
| `330_cad_drawing_sheet` | 1 | 2 | 1 | +1 | 17w/12draw/1img |
| `341_shipping_manifest` | 1 | 2 | 1 | +1 | 32w/1draw |
| `360_restaurant_menu` | 1 | 2 | 1 | +1 | 32w/1draw |
| `363_warranty_card` | 1 | 2 | 1 | +1 | 16w/1draw/15img |
| `390_wide_data_appendix` | 1 | 2 | 1 | +1 | 34w/1draw |
| `401_trifold_brochure` | 1 | 2 | 1 | +1 | 0w/1draw/21img |
| `406_passport_mrz_page` | 1 | 2 | 1 | +1 | 10w/1draw |
| `77_arabic_rtl_document` | 1 | 2 | 1 | +1 | 14w/4draw |
| `bus-timetable-station-left-times-right` | 1 | 2 | 1 | +1 | 47w/1draw |
| `eq-matrix-05` | 1 | 2 | 1 | +1 | 43w/1draw/17img |
| `itr-computation-with-slab-table` | 1 | 2 | 1 | +1 | 36w/10draw |
| `newsletter-3col-header-footer` | 1 | 2 | **2** | +1 | 29w/1draw/6img |
| `newspaper-2col-fullwidth-headline` | 1 | 2 | **2** | +1 | 526w/1draw/5img |
| `payslip-label-left-amount-right` | 1 | 2 | 1 | +1 | 17w/1draw |
| `price-list-2col-dense-right-aligned` | 1 | 2 | 1 | +1 | 88w/1draw |
| `price-list-right-aligned-amounts` | 1 | 2 | 1 | +1 | 41w/1draw |
| `script-devanagari-heavy-08` | 1 | 2 | 1 | +1 | 13w/1draw |
| `78_mixed_english_devanagari_line` | 1 | — | **2** | LO | — |
| `legal-indian-court-03` | 2 | — | **3** | LO | — |
| `script-tamil-01` | 1 | — | **2** | LO | — |

```
Google refused 23, LibreOffice refused 7, refused by both 4, Google-only 19
```

**20 of the 23 are exactly +1 page. There is no negative delta anywhere in the class.** 19 of the 23
are Google-only: LibreOffice renders the correct count, so the proxy is already right and Google is
the only renderer wrong. Every one of those 19 carries **one drawing on the surplus page** — the page
furniture — and 13 to 41 words of trailing text.

## What the budget arithmetic says, measured this run

`-Dp2w.debugBudget=1` on the tree engine, twips, `budget=16836` (the sheet):

| document | written | extra | pinned | cellGrow | written+extra vs budget |
|:--|--:|--:|--:|--:|:--|
| `payslip-label-left-amount-right` | 15365 | 1323 | 3153 | 3706 | 16688 ≤ 16836, then +pinned 19841 |
| `300_prescription_rx` | 16002 | 2751 | 927 | 1535 | 18753 > 16836 |
| `320_balance_sheet_statutory` | 15640 | 1271 | 1814 | 3507 | 16911 > 16836 |
| `newsletter-3col-header-footer` | 16847 | 19944 | 533 | 587 | **16847 > 16836 on `written` alone** |
| `newspaper-2col-fullwidth-headline` | 16389 | 12863 | 0 | 0 | 29252 > 16836 |
| `041122-Account_Opening_Form` (p1) | 16742 | 5925 | 4 | 553 | 22667 > 16836 |

Two facts follow, and neither is a theory:

1. **The engine's own declared geometry already overruns the sheet on `newsletter-3col-header-footer`
   by 11 twips** (0.55 pt) before any renderer is involved. That is why LibreOffice refuses it too.
   A page whose flow exceeds its own budget is a defect no cell construct can reach.
2. **Google's charge (`extra`) is 1.3k–20k twips — 65 pt to 997 pt — on documents whose entire
   surplus page is 13–41 words.** The page rewrite pays this by raising `ctx.autoPage`, which writes
   `w:lineRule="auto"`. Google honours `auto` as its *own* line box, which is TALLER than the
   hairline it replaces, so the construct cannot pay a positive `extra`. That is why the four arms
   measured on 11–12 Dec all failed: they were paying a debt in a currency the payer does not accept.

## Why the row arm in the 12 Dec finding is not available either

The 12 Dec finding proposed `w:trHeight hRule="exact"` as the next arm, on the grounds that
`atLeast` lets Google's taller box grow the row. Measured this run in the bytes:
`payslip-label-left-amount-right.docx` carries **18 `w:trHeight … w:hRule="atLeast"` declarations**
and zero `exact`. But `atLeast` is a deliberate design, not an oversight — `DocxWriter.java:1417`:
*"A row is written hRule="atLeast", so a taller line inside it only advances the row"*, and `:83`
says LibreOffice and Word honour the declaration under `atLeast`. Under `exact` a row whose declared
height is smaller than what the renderer puts in it **clips the text**, and the declared height is
`flowTwOf(cell) + wrapDebtTotalTw` — the model's sum, not the renderer's. So `exact` on the general
table path trades a page count for lost text, which is a worse document and a `.docx` check failure.

The band path at `:3600` uses `exact` legitimately because every paragraph in those cells carries
`w:lineRule="exact"` and its own `w:before`, so the renderer has no box of its own to add. The
general cell path does not have that property.

## What remains, and what the next arm must satisfy

* A construct that makes Google lay **less than `before + its own line box`** for a cell paragraph,
  while leaving `before + 0.8 * line` identical for LibreOffice. The 12 Dec finding proved that no
  `(before, line)` pair does both, so it must come from outside the paragraph: a real footer part
  (so the trailing 13–41 words stop consuming body height), or a section-level scale.
* `newsletter-3col-header-footer`'s 11-twip overrun on `written` is a separate, cheaper defect and
  it blocks the LO leg on its own.

## What would prove this wrong

A document in this class whose `extra` is small enough for the shave to pay (say under 300 twips)
and which still renders +1 page in Google. That would mean the rewrite is not firing at all rather
than firing in the wrong currency, and the fix would be in the page test rather than in the construct.
