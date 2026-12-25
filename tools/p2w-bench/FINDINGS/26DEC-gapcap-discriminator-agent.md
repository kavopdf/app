# 26 DEC — the gap-cap discriminator: is there a field at the 5 call sites that separates the 7 gainers from the 2 refusers?

**Agent read-only pass.** Clone `git clone --depth 1 https://github.com/kavopdf/app` at
`828f8715458af8b2be62445a3dcbe08dfd3c23ea` (25 Dec 2026), `DocxWriter.java` = 11,847 lines.
Nothing was built, converted, edited or pushed. Every `file:line` below was opened in that clone.
Numbers marked **measured** were read out of a file in the repository; **derived** is arithmetic on
those; **unmeasured** means the repository does not contain the number and it was not produced here.

---

## 0. Answer in one line

**YES — one predicate separates them, and it is a page property the surrounding block already
decides, not an existing `Ctx` field: *is this page being written by `columnPage()` as a fixed-height
column-band layout-table row* (`DocxWriter.java:4323`, the `before`-block flow emitted at `:4640`,
row height `flowTwOf(cell)` at `:4822`, `w:cantSplit` + `hRule="exact"` at `:4839-4841`) — both
refusers are band-row pages and none of the seven gainers is; it needs one `boolean` latched into
`Ctx` (the same one-line style as `ctx.inColumn`, set `:4756` / cleared `:4818`) to be readable at
the five `gapCapTw(ctx)` sites (`:6204`, `:6230`, `:7218`, `:7255`, `:7275`).** Every field that is
*already* in `Ctx` at those sites fails to separate (§2, rows 1, 2 and 4-12).

The predicate is established structurally on the ten documents the 26DEC finding measured (7 gainers,
2 refusers, and `65_two_col_full_width_figure_caption` which moved and did not gain), **not yet
measured on a renderer** — §4 says exactly what to measure and how, with the flags that already exist (`-Dp2w.debugCols`,
`-Dp2w.debugGaps`, `-Dp2w.debugBudget`).

---

## 1. Why the two refusers overflow and the seven do not (the mechanism the predicate keys on)

`gapCapTw` (`:677-679`) returns `ctx.spendGaps ? GAP_CAP_SPEND_TW : GAP_CAP_TW` = 20000 / 2400 twips
(`:529`, `:551`). At four of the five sites the comparison is a **threshold** — a gap above it is
written as an anchored DrawingML text box (`anchorBox`, `:6209`/`:6233`/`:7223`/`:7257`) instead of
as `w:before`, and Google rasterises that box (`04_chars_missing`). At the fifth (`:7275`) it is a
**clamp** on the absolute-gap fallback:

```java
7275  Math.round(Math.min(absTop - ctx.flowY, gapCapTw(ctx) / TWIPS_PER_PT) * TWIPS_PER_PT));
```

Raising the cap therefore does one thing everywhere: it turns an anchored line back into **flow
height** on a page whose `spendGaps` is false (`pageFits(page, ph)` is false, `:6528` → `:2588`).

Two facts then decide whether that extra height is absorbed or refused:

1. **Outside a column cell the page budget guard can absorb it.** `fitPage` (`:1853`) charges
   `beforeTw + lineTw` against `ctx.budgetTw`, gives the gap up first, then shortens the box, and
   only then returns `null` → `breakPage` (`:7305-7310`, `:6258-6263`). A page with room absorbs the
   gap; a page without room gets a **deliberate page break**, which is exactly a page-count refusal.
2. **Inside a column-band cell the guard does not run at all**, and the row cannot split.
   `fitPage` returns at its first line for `ctx.inColumn` (`:1854-1884`: "A cell's flow is bounded by
   its ROW's height … the page's budget has already been spent by the bands above the table"). The
   row's height is `flowTwOf(cell)` (`:4822`) — literally the sum of every `w:before` and `w:line`
   in the cell — written `w:trHeight … w:hRule="exact"` with `w:cantSplit` (`:4839-4841`). A band row is therefore
   an **indivisible, fixed-height unit** that either fits the sheet or moves to the next one whole.

`newspaper-2col-fullwidth-headline` is the second case in its purest form: at HEAD it emits exactly
one table, 2 cells, one row, `w:trHeight w:val="11667" w:hRule="exact"` with `w:cantSplit`
(**measured** in `benchmarks/gv-auto/newspaper-2col-fullwidth-headline.docx`;
`FINDINGS/NEWSPAPER-BAND-CHARGE-SPEC-15DEC-agent.md` §3.2 records the same row at HEAD:
"has a band row (columnPage): yes — 1 table, 2 cells"), and the sheet that appears on refusal is
that whole row — both columns' text, 8 blocks, blocks 0-3 and 4-7
(`FINDINGS/SURPLUS-SHEET-CENSUS-THE-NEWSPAPER-ROW-IS-11667-TWIPS-AND-CANNOT-SPLIT-15DEC-subagent.md`
§4(c)). The 26DEC finding's "526 words on newspaper page 2" is that row.
`Prakashan_Print_Fidelity_Handbook` is the same shape on one page: one `hRule="exact"` row of 9006 tw
among 80 rows (**measured** in the gv-auto docx), and per the 15DEC spec §3.2 its band row overflows
its sheet by 5.8 pt. Both are on the repository's list of column-band-row documents
(15DEC spec §3.2, 11 documents). **None of the seven gainers is on that list.**

So the refusers are not refused because their gap is bigger (a dose sweep already refuted size:
4800 tw still refuses both — 26DEC finding) but because **the page they sit on is a band row that is
already at the paper's edge**: any added flow height above it moves the whole row off the sheet.

---

## 2. Candidate predicates at the five call sites

Sites: **S1** `:6204` (`flowRow`, table-edge branch — *no* `inColumn` guard), **S2** `:6230`
(`flowRow`, pitch branch — guarded `!ctx.inColumn`), **S3** `:7218` (`flowFromBox`, table-edge —
guarded), **S4** `:7255` (`flowFromBox`, pitch — guarded), **S5** `:7275` (`flowFromBox`, abs-gap
clamp — *no* guard). `flowRow` is `:6172`, `flowFromBox` is `:7099`.

| # | predicate (field · line) | the 2 refusers | the 7 gainers | separates? | measured? |
|---|---|---|---|---|---|
| 1 | `ctx.spendGaps` (`Ctx:2211`, set `:2588`) | false on the page that moved | false on the page that moved | **NO — it is the arm's own scope.** `gapCapTw:678` already returns 20000 when `spendGaps` is true; the instrument overrides only the `false` branch (26DEC finding, "What was attempted"). So every one of the 10 moved documents has a `spendGaps == false` page. The scope the 26DEC finding names as "untried … gate the raised cap on `pageFits`, the existing `spendGaps` mechanism" **is the arm as built** | measured (by construction, code + instrument) |
| 2 | `ctx.inColumn` (`Ctx:2341`, set `:4756`, cleared `:4818`) | false at the gap that moved | false | **NO.** Already in the guard at S2/S3/S4, so it can only bite at S1/S5 — and the converted gaps are **outside** any `w:tc`: the newspaper's only text box is a page-anchored caption at `posOffset` 4347038 EMU = 342.3 pt, outside the cell, and all 349 Prakashan text boxes are outside cells (**measured** in the gv-auto docx: `txbx_in_cell = 0` for both). A gap above the columns is written at `:4640`, before any cell exists | measured (stale docx — see §5) |
| 3 | **"this page is a column-band row"** = `columnPage(...)` returned true at `:3919` / the `before`-block loop at `:4640`; nearest existing page properties `hasColumnBands(page)` `:6520` and `page.columns >= 2` (`PdfToWord.java:734`, set `:1116`, `:1342`) | **YES for both** | **NO for all seven** (see §3) | **YES — the only candidate that does** | measured for 7 of the 10 documents in the 26DEC table; 3 unmeasured (§3) |
| 4 | `ctx.budgetTw - ctx.flowTw` (room left; `Ctx:2178`, `:2134`) | newspaper: **NO.** At the caption gap the flow is at 169.80 pt = 3396 tw against `budgetTw` = 16836 tw (`:645` `PAGE_ROUNDING_TW` = 2, `:2578`) → **13440 tw (672 pt) of room**, so any gap that converts (≥ 4800 tw = 240 pt, because dose 4800 still refuses both) passes this test with room to spare. The page breaks *afterwards*: the caption takes its own y (≈342 pt, its `posOffset`), the band row is then 583.35 pt tall and no longer fits (**derived**: 350 + 583.35 = 933.35 pt > 841.89) → `fitPage` returns null at the row's first line → `breakPage` (`:7305-7310`) | unmeasured | **NO (predicted)** | unmeasured |
| 5 | `ctx.flowTw + ctx.googleExtraTw + gapTw <= ctx.budgetTw` (`Ctx:2134`, `:2140` charged `:6408`; the exact sum the page test uses at `:2705`, `:2753`) | unmeasured. This sum knows Google's per-line charge but not the 118 pt row-top optimism | unmeasured | **unmeasured — the strongest remaining numeric candidate** | unmeasured |
| 6 | `ctx.pageInkBottomPt` (`Ctx:2185`, set `:3910`) | newspaper: band bottom 717.49 pt vs 841.89 pt sheet → 124 pt of slack → a `> pageHeight`-style test does **not** fire | unmeasured | **NO (predicted)** | partially measured (15DEC spec §1.4 band extent) |
| 7 | `ctx.pageRowCount` / `ctx.pageRuledRowCount` (`Ctx:2197` / `:2209`, set `:3911-3912`) | newspaper: **1** table row (the band row); Prakashan: ~80 rows, 1 exact | 330_cad (gainer) has 2 tables / 40 cells; 66, magazine, gst, 65 have **0** tables (`benchmarks/CENSUS.csv`) | **NO** — not monotone: 330 carries 40 cells and gains; newspaper carries 1 row and refuses | measured (CENSUS + docx) |
| 8 | `ctx.squeeze` (`Ctx:2415`, set only at `:3301` in the squeeze ladder) | 1f at the call sites of the first (measuring) pass; newspaper's model **fits** (753.15 < 841.89) so the ladder would leave it 1f | 1f | **NO** — not set yet when the call sites run, and 1f on the refuser anyway | measured (code + 15DEC spec §1.4) |
| 9 | `ctx.secCols` (`Ctx:2287`) | **1** — a band-row page's section stays single-column by design (`:3893-3895`) | 1 | **NO** | measured (code) |
| 10 | `ctx.measuring` (`Ctx:2417`) / `ctx.autoPage` (`Ctx:2176`) / `ctx.positioned` (`Ctx:2221`) | no distinction | no distinction | **NO** | measured (code) |
| 11 | the gap's own size (dose) | gaps ≥ 4800 tw (both still refuse at dose 4800) | gaps ≥ 4800 tw too (20_numbered, magazine, 330, 400, 65 all still move at 4800) | **NO — refuted by the dose sweep** (26DEC finding, dose 4800 table) | measured |
| 12 | `ctx.cellPicTopPt` (`Ctx:2332`) — the placed-picture band above a cell | newspaper: **yes** (photo band 175.70→340.11 pt, 164.41 pt of the 191.05 pt cell gap) | unmeasured | **NO** — it is true only inside `inColumn`, where S3 is already guarded, and the 15DEC spec's own diff (§2.2) already uses it for a different defect | measured for newspaper only |

---

## 3. The predicate, and which of the nine it separates

**Predicate (name it `bandRow`):** *this page is being written as a column-band layout-table row* —
i.e. `columnPage()` passed its refusals and reached `:4640` (`for (Object b : before) emitBlock(sb, b,
ctx);`) on the current page. Set a `boolean` there; clear it with the other per-page fields at
`:2536-2561`. Then `gapCapTwEff` returns the raised dose only when `!ctx.bandRow` (equivalently: keep
2400 on a band-row page).

Why a latch and not the existing page properties:

* `hasColumnBands(page)` (`:6520`) is the right *idea* but the file's own comment at `:2581-2584`
  records that it **over-fires** — a form or brochure page's gutters tag field rows `column > 0`
  without any band row being emitted. Over-firing here is conservative (it would deny the raised cap
  to a gainer and cost its gain), so it is not safe as the gate without measuring the seven.
* `page.columns >= 2` (`PdfToWord.java:734`) is a page property but `columnPage` starts from it and
  then **refuses** (`colRefuse`, `:4317`, `:4333-4355`, `:4478`, `:4507`, `:4591`, `:4605`, `:4626`)
  for pages that never get a band row — again over-firing, and the refusal reason is exactly what
  the `-Dp2w.debugCols` flag prints (`:4318`).
* `ctx.inColumn` is the per-cell shadow of the same fact and is already used where it can be
  (S2/S3/S4); it is false at the gap that actually moved in both refusers (§2 row 2).

Evidence per document (**measured** unless marked):

| document | band row? | number |
|---|---|---|
| `newspaper-2col-fullwidth-headline` | **YES** | 1 table / 2 cells / 1 row, `w:trHeight 11667 hRule="exact"`, `w:cantSplit` (gv-auto docx; 15DEC spec §3.2); refusal sheet = that row (§4(c) of the surplus-sheet census) |
| `Prakashan_Print_Fidelity_Handbook` | **YES** | one `hRule="exact"` row of 9006 tw among 80 rows (gv-auto docx); 15DEC spec §3.2: "row 53 `w:trHeight` 9006 … its band row overflows its sheet by 5.8 pt"; CENSUS `docx_tables` 12, `docx_cells` 316 |
| `330_cad_drawing_sheet` | no | CENSUS `docx_tables` 2 / `docx_cells` 40, but both are **real** tables: `w:trHeight … hRule="atLeast"`, `w:tblBorders … w:val="single"` — not a band row |
| `66_two_col_footnotes_bottom` | no | CENSUS `docx_tables` 0 |
| `magazine-2col-pullquote-spanning` | no | CENSUS `docx_tables` 0 |
| `gst-invoice-horizontal-rules-only` | no | CENSUS `docx_tables` 0 **and** the HEAD docx (`benchmarks/gverify-stage/`, sha256 of `word/document.xml` = `0e78176d…`, identical to `benchmarks/gverify/gst-invoice-horizontal-rules-only.json`'s `docxml`) has 0 `<w:tbl>` |
| `65_two_col_full_width_figure_caption` | no | CENSUS `docx_tables` 0 |
| `20_numbered_list_separate_column_txtpos` | **unmeasured** | absent from `benchmarks/CENSUS.csv` (158 of 244 documents) |
| `331_pid_diagram` | **unmeasured** (suggestive no: the `tools/engine-verify/--help/` docx, not a HEAD hash, has 0 tables and 50 text boxes) | — |
| `400_comic_page_speech_bubbles` | **unmeasured** | absent from CENSUS |

Two caveats that matter and are stated plainly:

1. **The newspaper/Prakashan text boxes are outside cells** (§2 row 2), so the gap that moved is in
   the page's `before` flow, written at `:4640` — the latch at `:4640` covers it; `inColumn` does not.
2. **The gate is a page-level deny, so it is only safe if no gainer has a band row.** Three of the
   seven are unmeasured. The measurement in §4 settles it in one conversion run.

---

## 4. What to measure next (no engine change needed for step 1)

1. **Which pages are band-row pages, per document — flags that already exist.**
   `-Dp2w.debugCols=1` prints `COLS <doc> page=<n> refuse=<why>` from `colRefuse` (`:4317-4321`) and
   prints nothing for a page that reaches the band row; `-Dp2w.debugGaps=1` prints
   `GAPS fits=… bands=… spend=… ph=…` (`:2589-2593`). Convert the nine documents at HEAD with both
   flags and record, per page: band row yes/no, `fits`, `spend`, `bands`. This alone answers the
   three unmeasured gainers (20_numbered, 331, 400) and confirms the four CENSUS zeros.
2. **Per-gap census at the five sites.** In the `gapCapTwEff` instrument, log one line per gap the
   raised dose would convert: `doc, page, site line number, gapTw, inColumn, bandRow, budgetTw,
   flowTw, googleExtraTw, pageInkBottomPt, bandRowTw, rowTopPt + rowTw/20 vs ph`. Predicted shape if
   the predicate is right: **all** converted gaps in the two refusers are on a `bandRow` page and
   their `rowTopPt + rowTw/20` is at or past `ph` in Google's row-top (288.0 pt for newspaper, 15DEC
   spec §2.3); **all** converted gaps in the seven gainers are on non-band-row pages.
3. **Then the gate, and only the gate:** latch `ctx.bandRow` at `:4640`, clear it with the per-page
   reset, and make `gapCapTwEff` return `GAP_CAP_TW` when it is set. Build, convert 244, `gcheck` the
   10 moved documents, `regress.py --check`. Pass criterion: newspaper stays at 1 page and Prakashan
   at 10, the 7 gainers keep their gains (20_numbered CLEAN, 66 7→2, gst 10→4, magazine 9→4,
   330 4→2, 331 9→8, 400 7→6) and 65 stays at 8.
4. **If a gainer turns out to have a band row**, fall back to the finer version of the same fact:
   gate on the band row's own bottom against the paper —
   `rowTopPt + rowTw/20 > ph - BAND_ROW_SLACK` — computed where the row height is known (`:4679`,
   `:4822`, `:4839-4841`) and latched for the next page's call sites (the call sites that fire first, at
   `:4640`, run before the height is known, so it must be a per-page latch, not a live read).
5. **Do not re-spend** the two refuted arms: the row-mate attach (attempt 1) and the bare dose
   (attempts 2/10 and the 26 Dec replication). The `pageFits`/`spendGaps` scope the 26DEC finding
   names as untried is already the arm's definition (§2 row 1) and is not a new lever.

---

## 5. What is unmeasured, and what could not be checked here

* **Unmeasured:** whether any of `20_numbered_list_separate_column_txtpos`, `331_pid_diagram`,
  `400_comic_page_speech_bubbles` has a band row (absent from `benchmarks/CENSUS.csv`, and no HEAD
  `.docx` for them in the repository — the `tools/engine-verify/--help/` copies do not match the
  `gverify` `docxml` hashes).
* **Unmeasured:** the per-page values of `budgetTw`, `flowTw`, `googleExtraTw`, `pageInkBottomPt`
  and `spendGaps` for all nine at HEAD. The `-Dp2w.debugGaps` / `-Dp2w.debugBudget` prints exist
  (`:2589-2593`, `:2671-2676`) but no run of them over these nine is stored in the repository.
* **Stale artefacts:** `benchmarks/gv-auto/*.docx` are **not** HEAD output — their `word/document.xml`
  sha256 differs from the `docxml` field of `benchmarks/gverify/<doc>.json` for newspaper, Prakashan
  and 330 (only `benchmarks/gverify-stage/gst-invoice-horizontal-rules-only.docx` matches). The
  structure counts quoted from the gv-auto copies (1 table/2 cells/11667 exact for newspaper; one
  exact 9006 row for Prakashan; `txbx_in_cell = 0`) are therefore **stale-but-consistent** with the
  15DEC spec, which was written at HEAD and reports the same band rows.
* **Not verified here:** whether the converted gap in `Prakashan_Print_Fidelity_Handbook` sits on the
  same page as its band row (its refusal sheet is page 11 with 170 words + 64 drawing objects per
  the 26DEC finding). That is step 2 of §4.
