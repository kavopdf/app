# PDF → DOCX: root cause of the worst `share5` regressions, 15 Nov 2026 baseline → HEAD

**Read-only git archaeology + static analysis.** No build was attempted (no JDK, no 244-PDF corpus, 300 s
command limit). Nothing in the clone was modified.

| | |
|:--|:--|
| repo | `https://github.com/kavopdf/app`, cloned to `/scratch/work/CS` |
| HEAD analysed | `9bdb3e46` *"claim: fixer takes the slot"* (07 Dec 2026) |
| history available | 5 602 commits, back to 13 Nov 2026 (deepened past the `--depth 200` clone, which only reached 06 Dec) |
| baseline state | engine `ead0d0ef` (15 Nov 09:04) — named by `f6ab6874` as *"the only state that reproduces the 15 Nov ranking exactly"* |
| engine commits in scope | **79** commits since 15 Nov touch `app/src/main/java/com/kavopdf/app/engine/` (full list, Appendix A) |
| rows analysed | all **28** `[regression]` rows `pending.py` prints (the brief names the top 3 by hand) |

**Answer in one line:** two commits nine hours apart on 27 Nov are the whole story — `8fb4f503`
(the row rung, `ROW_RUNG_UNDER_TW = 10`) and `33863086` (the cell-fill block). They explain 26 of the
28 rows; a third commit, `accfd263` (4 Dec), re-opened the rung on six of them. Everything else in the
79-commit window is either reverted, `.txt`-side, or does not move a height-bearing attribute.

---

## 0. Method — how each row was attributed

Three independent lines of evidence, none of them a guess:

1. **Snapshot bisection of the committed ranking tables.** `benchmarks/RANKING.csv` was re-committed
   57 times between 15 Nov and 07 Dec. Each commit is a full-corpus measurement stamped with the
   engine it measured. Reading the `share5` column of every one of those 57 tables gives, per
   document, the *first snapshot that carries the final value* and therefore the commit window in
   which the damage appeared. 42 of the 57 tables are distinct. Appendix B reproduces the transition
   for every row. This is the primary attribution: it is measured, and it is per document.
2. **The commit set of each window.** `git log <before-table>..<after-table> -- app/src/main/java/.../engine/`
   gives the engine commits that could have caused a transition. In the 27 Nov window that set is
   exactly two commits; in the 4 Dec window it is exactly one.
3. **The repo's own per-document XML-diff study**, which I cross-checked rather than trusted:
   `tools/p2w-bench/FINDINGS/29NOV-REGRESSIONS-ROOT-CAUSED-84-OF-84-TWO-COMMITS-0530-fixer.md`
   builds five engines, converts all 214 PDFs with each, and diffs `word/document.xml` attribute by
   attribute. It partitions all 84 regressions into cell-fill-only (53), rung-only (26), both (5),
   neither (0), and gives per-document `ΔΣtrHeight` and per-cell `Δ w:before`. I verified its two
   named commits are the only two engine commits in the transition window, and that its arithmetic
   matches the published numbers (e.g. `very-long-single-column-table`: 99 rows × −10 tw = −990 tw =
   −49.5 pt).

**The instrument, established from source, because the repo's own documents disagree about it.**
`share5` is computed by `benchmarks/p2w.py:measure_doc()` (line 1359), which calls `conv()` (line
873) → `soffice_pdf()` (line 877). **`RANKING.csv`, `RANKING-BASELINE.csv` and therefore every
"before → after" in `pending.py` are a LibreOffice render.** The 29 Nov study (§1) states the
opposite ("`RANKING.csv` therefore measures Google's layout"); that statement is wrong, and the 2 Dec
and 7 Dec findings are right. This matters, because it is the reason the rung is a trade: it was
calibrated on Google's `w:trHeight` staircase and is measured here on a renderer that lays the
declaration literally.

---

## 1. What "since 15 Nov" actually covers

The baseline is engine `ead0d0ef`. Eleven engine commits landed between 16 Nov and 17 Nov 21:12 and
were **reverted wholesale** by `f6ab6874` *"restore the engine to ead0d0e: the only state that
reproduces the 15 Nov ranking exactly"* — which also records that `cf2f9c6f` alone had regressed
seventy-one documents. `git log ead0d0e..HEAD -- engine/` after that point is the real candidate set:
68 commits, of which the ones that change a **height-bearing** attribute are very few. The rest are
`.txt`-side (`TxtWriter.java`), colour/font naming, glyph claiming, or reverted within hours.

---

## 2. (a) The table — document, share5 before/after, culprit commit, construct

`share5` is quoted from `pending.py` (i.e. `RANKING-BASELINE.csv` → `RANKING.csv`). Rows 1–14 are the
first fourteen `[regression]` rows `pending.py` prints and are the brief's target set; rows 15–28 are
the remainder of the 28 and are included because they share the same two causes.

| # | document | before | after | named culprit commit(s) | the code construct |
|--:|:--|--:|--:|:--|:--|
| 1 | boq-tender-bill-of-quantities | 7.10 | 41.48 | `8fb4f503` *p2w fixer 27nov: table gap spent as w:before (70%), pitch-bound rows declared 10 twips under…* | row rung: `rowHeightTw -= ROW_RUNG_UNDER_TW` on every pitch-bound row (26 rows, ΔΣtrHeight −260 tw = −13.0 pt) |
| 2 | very-long-single-column-table | 6.87 | 38.84 | `8fb4f503` (same) | row rung, 99 rows, ΔΣtrHeight −990 tw = **−49.5 pt** cumulative |
| 3 | balance-sheet-and-profit-loss | 6.20 | 36.69 | `8fb4f503` (same) | row rung, 47 rows, −470 tw = −23.5 pt |
| 4 | price-list-2col-dense-right-aligned | 2.69 | 27.89 | `33863086` *engine: a single-line cell is written at its row's height, because Google lays the cell* | cell fill: `cellBeforeTw = rowHeightTw - cellBoxTw` raises the cell's `w:before` by its row shortfall (245 cells, +13 077 tw) |
| 5 | table-across-page-break-repeated-header | 9.41 | 33.52 | `8fb4f503` (same) | row rung, 45 rows, −450 tw = −22.5 pt; the repeated header row takes the rung on every page |
| 6 | property-tax-receipt | 10.78 | 27.45 | `8fb4f503` (same) | row rung, 21 rows, −210 tw = −10.5 pt |
| 7 | 360_restaurant_menu | 34.43 | 50.18 | `33863086` (same) | cell fill, 64 cells, +3 444 tw |
| 8 | mutual-fund-statement | 12.05 | 27.80 | `8fb4f503` (same) | row rung, 31 rows, −310 tw = −15.5 pt |
| 9 | 41_coloured_headings_white_bg | 0.00 | 14.14 | `33863086` **and** `accfd263` *engine: the pitch rung is a table-level decision (+3 clean, 0 regressions)* | cell fill (0.00 → 2.16), then `accfd263`'s widened rung takes it 2.16 → 14.14 at the 04 Dec table |
| 10 | form16-part-b | 12.32 | 26.45 | `8fb4f503` (same) | row rung, 31 rows, −310 tw = −15.5 pt |
| 11 | 365_recipe_card | 0.02 | 13.84 | `33863086` **and** `accfd263` | cell fill (0.02 → 1.30), then `accfd263` 1.30 → 13.84 |
| 12 | bus-timetable-station-left-times-right | 0.27 | 11.40 | `33863086` (same) | cell fill, 165 cells, +10 428 tw |
| 13 | bank-statement-5-pages | 3.09 | 13.97 | `8fb4f503` (same) | row rung, **125 rows**, −1 250 tw = −62.5 pt (largest single-table total in the corpus) |
| 14 | price-list-right-aligned-amounts | 1.79 | 12.37 | `33863086` (same) | cell fill, 152 cells, +7 264 tw |
| 15 | 06_rect_paid_stamp_red_transparent | 0.00 | 10.54 | `33863086` **and** `accfd263` | cell fill (0.00 → 6.90), then `accfd263` 6.90 → 10.54 |
| 16 | marksheet-university-consolidated | 16.78 | 27.14 | `8fb4f503` (same) | row rung, 21 rows, −210 tw = −10.5 pt |
| 17 | 56_table_indented_from_margin | 0.00 | 7.82 | `33863086` **and** `accfd263` | cell fill (0.00 → 4.13), then `accfd263` 4.13 → 7.82 |
| 18 | 79_inr_indian_digit_grouping_table | 0.74 | 7.77 | `33863086` (same) | cell fill, 34 cells, +2 544 tw |
| 19 | 35_four_typefaces_one_page | 2.19 | 9.10 | `33863086` (same) | cell fill, 35 cells, +2 590 tw |
| 20 | 03_stamp_vertical_90deg | 16.98 | 23.28 | `33863086` (same) | cell fill, 89 cells, +3 025 tw (peak 34.38 at 04 Dec; partly recovered to 23.28 by `53cf3289`) |
| 21 | 33_sans_nondefault_body | 4.49 | 10.73 | `33863086` (same) | cell fill, 18 cells, +1 332 tw |
| 22 | marksheet-subject-left-marks-right | 4.55 | 10.71 | `accfd263` | rung widened to the `pitchRungRows > 1` + `rungToPitch` path; rose at the 04 Dec table, the only engine commit in that window |
| 23 | 10_stamp_as_image | 0.00 | 5.90 | `33863086` **and** `accfd263` | cell fill (0.00 → 4.68), then `accfd263` 4.68 → 5.90 |
| 24 | 311_fir_police_form | 0.00 | 5.59 | `8fb4f503` (same) | row rung, 13 rows, −130 tw = −6.5 pt |
| 25 | eq-display-02 | 4.35 | 9.54 | **unattributed** | rose at the 05 Dec table (engine `80af8cbf`); the only engine commits in that window are `0f1abfc7`/`b8447c4a` (`TxtWriter`), `5f025c38` (`PdfToWord`, widget text) and `f4fc9555` (t12 tick). No height-bearing construct identified, so: unattributed rather than guessed |
| 26 | payslip-label-left-amount-right | 5.59 | 10.47 | `33863086` (same) | cell fill, 81 cells, +4 096 tw |
| 27 | 74_balance_sheet_indented_subitems | 0.03 | 4.80 | `33863086` (same) | cell fill, 30 cells, +1 500 tw |
| 28 | two-tables-stacked-with-no-gap | 17.20 | 21.93 | `8fb4f503` (same) | row rung, 13 rows, −130 tw = −6.5 pt |

Every `ΔΣtrHeight` and `Δ w:before` above is the 29 Nov study's per-document measurement of
`word/document.xml` between engine `ead0d0ef` and HEAD — not my inference.

### How sure is each attribution

| evidence class | rows | what it means |
|:--|--:|:--|
| rung disabled (`ROW_RUNG_UNDER_TW = 0`) restores the document — measured on a built engine | 1, 2, 3 (plus table-with-no-header-row, electricity-bill, mobile-bill) | direct falsification, `37be1707` |
| rung guard `laidTw(h-10) < laidTw(h)` improves the document — measured on a built engine, 07 Dec | 5, 6, 8 (and 1, 3) | `FINDINGS/07DEC-RUNG-THREE-FORMS-MEASURED-NONE-LANDABLE-fixer.md` |
| attribute-level XML diff, all 84 classified, 0 left in "neither" | 1–3, 5, 6, 8, 10, 13, 16, 24, 28 (rung) / 4, 7, 12, 14, 18–21, 26, 27 (cell fill) | `FINDINGS/29NOV-…84-OF-84-TWO-COMMITS…` |
| snapshot-window attribution only (one engine commit in the window, no per-document bisect) | 9, 11, 15, 17, 22, 23 | `accfd263` |
| **unattributed** | **25** | no construct identified |

---

## 3. The ONE construct

> **`ROW_RUNG_UNDER_TW = 10` in `DocxWriter.java` — every pitch-bound table row is declared 10 twips
> (0.5 pt) shorter than the pitch it is reproducing, and the loss is cumulative down the table.**
> Introduced by `8fb4f503` (27 Nov 02:13), widened by `accfd263` (4 Dec 14:03).

```java
// DocxWriter.java:54  (HEAD 9bdb3e46)
private static final int ROW_RUNG_UNDER_TW = 10;
// DocxWriter.java:7085, inside table(StringBuilder, PdfToWord.Table, Ctx)  [6383–7807]
if (pitchBinds && footRoom && rowHeightTw > ROW_RUNG_UNDER_TW) rowHeightTw -= ROW_RUNG_UNDER_TW;
```

**Why this is the construct and not a symptom.** A per-row 0.5 pt error is invisible on a two-row
table and catastrophic on a hundred-row one, because nothing ever gives it back: the row loop emits
`w:trHeight` once per row and there is no accumulator. `very-long-single-column-table` is 99 rows →
−49.5 pt (103 px at 150 DPI); `bank-statement-5-pages` is 125 rows → −62.5 pt. The header block above
the table stays put, and everything from the table to the foot of the last page is displaced, which
is exactly the `share5` ≈ 33–47 shape and the `median_pt` 1.44 → 3.84 / 0.96 → 4.80 these documents
show. It also explains why the damage is worst on the three documents the brief names: all three are
tall uniform-pitch tables, and one of them (`table-across-page-break-repeated-header`) takes the rung
again on the repeated header row of every page.

**Provenance of the 10 twips, and why it is wrong here.** The commit calibrated it on one document:
*"Google lays a declared w:trHeight about 1.5x the declaration's own change: on mobile-bill, declared
360 lays 19.15 pt, 350 lays 18.40…"* — a four-point fit on a page whose pitch is 18.40 pt. On every
document in the rung cluster the declaration **already equals the pitch** (360 tw = 18.0 pt), so the
subtraction is an arithmetic error against the pitch, not a correction of it. In LibreOffice — the
renderer `share5` actually uses — `w:trHeight` is laid literally, so the rung is a pure 0.5 pt shrink
on every row with nothing to compensate it. That is the whole mechanism, and it is why the same
commit is *good* in Google and *bad* in the table the gate reads.

**Which of the 14 it should restore:** by structure, **8 of the 14** — boq-tender-bill-of-quantities,
very-long-single-column-table, balance-sheet-and-profit-loss, table-across-page-break-repeated-header,
property-tax-receipt, mutual-fund-statement, form16-part-b, bank-statement-5-pages. Of those, 5 have
a *measured* restoration under the 7 Dec guard (boq 41.48 → 31.47, balance-sheet 36.69 → 25.74,
table-across 33.52 → 20.84, property-tax 27.45 → 15.52, mutual-fund 27.80 → 11.32), and 1 is measured
*worse* under it (very-long 38.84 → 41.34). 2 of the 8 (form16-part-b, bank-statement-5-pages) have
never been put through a rung guard.

**Caveat I will not paper over.** By raw row count the *other* construct is the bigger group: the
cell-fill block `33863086` covers **15 of the 28** rows against the rung's 11 (see §4). The rung wins
on damage — it owns the four largest rises (+34.85, +34.27, +30.49, +24.11) and the three documents
the brief names — and the cell-fill block wins on count. Both are needed; neither alone closes the
list.

---

## 4. (b) Grouped cause counts

| cause | commit | rows | count | rows |
|:--|:--|:--|--:|:--|
| **C1 — cell fill: `w:before` raised to the row's shortfall** | `33863086` (27 Nov 11:57) | 4, 7, 9, 11, 12, 14, 15, 17, 18, 19, 20, 21, 23, 26, 27 | **15** | of which 10 are pure C1 and 5 also rose again under C3 |
| **C2 — row rung: `w:trHeight` declared 10 tw under the pitch** | `8fb4f503` (27 Nov 02:13) | 1, 2, 3, 5, 6, 8, 10, 13, 16, 24, 28 | **11** | owns the 4 largest deltas |
| **C3 — rung widened to the table level (`pitchRungRows > 1`, `rungToPitch`)** | `accfd263` (4 Dec 14:03) | 22 (sole cause); 9, 11, 15, 17, 23 (second rise) | **6** | 1 new, 5 compounded |
| **unattributed** | — | 25 | **1** | `eq-display-02` |
| | | | **28** | |

In the **top 14** the split is C2 = 8, C1 = 6, C3 = 0 (C3's rows all sit below rank 14).

Two things the group counts deliberately exclude, both measured as inert by the 29 Nov study:
`SPACER_SPEND_FRAC = 0.70` (same commit `8fb4f503`) rewrites `w:spacing` in 203 of 214 documents but
leaves the total `w:before + w:line` unchanged in every one — **0 documents attributed**; and the
per-row `tcBorders` separator `139599fd` adds ink, not height — **0 documents attributed**.

### Cross-check: not every "regression" is product-visible

`share5` is LibreOffice. The Google record in `benchmarks/gverify/*.json` says:

| document | share5 (LO) | Google checks | displacement record |
|:--|--:|:--|:--|
| boq-tender-bill-of-quantities | 41.48 | **46/47**, fails only `60_text_column_right_edge` | `n_out: 0`, `med_dy: 0.8` — **no displacement at all** |
| balance-sheet-and-profit-loss | 36.69 | 45/47 | `med_dy: −15.9`, page 2 `every_run_out: true`, worst 160 pt |
| table-across-page-break-repeated-header | 33.52 | 42/47 | `med_dy: −39.1`, pages 2–3 `every_run_out: true`, worst 399.6 pt |
| very-long-single-column-table | 38.84 | 43/47 | `med_dy: −4.5`, pages 2–3 `every_run_out: true`, worst 650.5 pt |

So rank 1 (`boq`) is a LibreOffice-only artefact — it is text-alignment damage in a renderer nobody
ships. Ranks 2, 3 and 5 are real in the product. This is the same conclusion the 7 Dec finding
reaches from the other side: *"`electricity-bill` is 47/47 clean in Google on this engine at share5
36.78… A baseline that calls a clean document damaged is the baseline's error."*

---

## 5. (c) The three highest-value candidate fixes

Line numbers are **HEAD `9bdb3e46`**. Note they have moved since the 28 Nov study: the cell-fill block
was `7010–7014` there and is `7540–7544` now; the rung was `6601` and is `7085`.

### 1. Guard the rung so it only fires where it moves Google's laid height — `DocxWriter.java:7085`

```java
// table(), line 7085 — current
if (pitchBinds && footRoom && rowHeightTw > ROW_RUNG_UNDER_TW) rowHeightTw -= ROW_RUNG_UNDER_TW;

// proposed (patch already written: FINDINGS/0001-rung-only-when-it-moves-googles-laid-height.patch)
boolean rungMovesLaid = laidTw(rowHeightTw - ROW_RUNG_UNDER_TW) < laidTw(rowHeightTw);
if (pitchBinds && footRoom && rungMovesLaid && rowHeightTw > ROW_RUNG_UNDER_TW) rowHeightTw -= ROW_RUNG_UNDER_TW;
```

`laidTw()` already exists at `DocxWriter.java:69`. **Measured 07 Dec on 15 probe documents: 9 better,
1 worse, 2 unchanged.** Restores boq −10.01, balance-sheet −10.95, table-across −12.68,
property-tax −11.93, mutual-fund −16.48, electricity-bill −16.07, salary-slip −12.50, mobile-bill
−9.61. **Blocker:** `very-long-single-column-table` 38.84 → 41.34. **Next step that decides it:** a
Google render of that one document plus `table-inside-two-column-page` — both have no Google verdict
on this engine. If the LibreOffice rise is proxy damage, this is landable and closes 5 of the 14
outright.

### 2. Re-scope the cell fill so it cannot raise `w:before` inside a row that already carries a `trHeight` — `DocxWriter.java:7540–7544`

```java
// table(), cell loop — current
int deficitTw = rowHeightTw - cellBeforeTw - cellBoxTw;
if (vspan <= 1 && !cell.isEmpty() && rowTwHere > 0 && cellBoxTw > 0
        && !rungToPitch && deficitTw > 0 && deficitTw * 4 <= rowHeightTw) {
    cellBeforeTw = rowHeightTw - cellBoxTw;
}
```

Largest group (**15 of 28**) and, on the LibreOffice table alone, the most valuable single change:
disabling it pays the debt 84 → 31 and takes 29 documents back to clean
(`benchmarks/RANKING-ARMC-02DEC.csv`). **But a bare disable is refuted.** Google, 04 Dec: it takes
`362_price_list_dense` and `16_right_aligned_amounts_txtpos` from 42/42 PASS to 41/42 FAIL on
`18_displacement`, net **−1** clean document. So the fix is not "disable" — it is to make the raise
conditional on the row *not* already being held at its own `trHeight` by the declaration, which is
what the 29 Nov study recommends and nobody has built. **Highest value, highest uncertainty.**

### 3. Revert the 4 Dec widening of the rung — `DocxWriter.java:7077–7082` (and the `pitchRungRows` pre-pass at `6855–6908`)

```java
// table(), row loop — added by accfd263
if (!footRoom && pitchRungRows > 1 && pitchTwHere > 0
        && laidTw(rowHeightTw - ROW_RUNG_UNDER_TW) <= pitchTwHere
        && (lowest - topPtHere) <= pitchTwHere / (float) TWIPS_PER_PT) {
    footRoom = true;
    rungToPitch = true;
}
```

This is the **only engine commit** between the 04 Dec 03:18 table and the 04 Dec 16:35 table, and six
rows rose in exactly that step (9, 11, 15, 17, 22, 23). Its commit message claims *"0 regressions,
84 still worse than baseline (same 84)"* — the table published four hours later on that same engine
shows six of the 28 rising. Two independent statements in the repo contradict each other and nothing
has reconciled them. **Cheapest to test:** revert this one clause and re-measure the six; `rungToPitch`
"never fires on any of the probe documents" (7 Dec), so the clause may be dead weight.

### What not to do

The **joint revert** (`ROW_RUNG_UNDER_TW` 10 → 0 *and* cell-fill disabled) is the only change ever
measured that takes the debt to **zero** — 84 → 0, mean `share5` 7.2034 → 3.6705, better than the
15 Nov baseline itself (`FINDINGS/02DEC-JOINT-REVERT-PAYS-84-DEBT-TO-ZERO-fixer.md`). It is also
**refuted in Google** and must not be landed (`ARMC-REFUTED-IN-GOOGLE-TWO-CLEAN-DOCUMENTS-REGRESS-04DEC-fixer.md`).

---

## 6. (d) What I could NOT verify without a build

Stated plainly, because several of the numbers above are quoted rather than produced by me:

1. **Nothing was compiled, converted or scored.** No JDK, no corpus, 300 s command limit. Every
   `share5` figure is read from a committed CSV; every `ΔΣtrHeight` / `Δ w:before` is read from the
   29 Nov study's committed measurement. I re-derived the *attribution* (which commit, which window),
   not the numbers.
2. **I could not separate `8fb4f503` from `33863086` myself.** Both landed inside one table window,
   so my snapshot bisection localises both to "27 Nov, 20:43 table". The per-document split between
   them is the repo's XML-diff study, which I cross-checked structurally (they are the only two
   engine commits in the window; its arithmetic matches the published deltas) but did not re-run.
3. **The 4 Dec group (6 rows) is attributed by window, not by bisect.** `accfd263` is the only engine
   commit in it, but I cannot demonstrate per-document that it caused each rise, and its own commit
   message denies any regression. Unresolved.
4. **`eq-display-02` is unattributed.** Its rise falls in a window containing only `.txt`-side and
   widget-text commits; I found no height-bearing construct and did not invent one.
5. **Whether restoring the 15 Nov geometry restores the 15 Nov score is not established.** The 29 Nov
   study checks the restored geometry is byte-identical in every height-bearing attribute but never
   re-renders; the 2 Dec run scores the joint revert only in LibreOffice, and Google refutes it.
6. **The direction of the trade on the ~34 collateral documents** (those whose geometry moves under a
   revert but which are not currently regressions) is **not stated** by any data in the repo: there is
   no committed 15 Nov `gverify` baseline to compare against.
7. **The 2 documents between "84 measured" and "82 reported"** (`regress.py`'s `_allowed` branch) are
   not identifiable — the tree that produced the report is gone.
8. **I did not run `pending.py`'s proxy split.** The shallow clone I was told to make (`--depth 200`)
   reaches back only to 06 Dec, so `pending.py` printed *"git history is not readable in this clone,
   so the proxy split did not run"* and listed 69 rows as work without checking Google. I deepened the
   clone (`git fetch --deepen=5000`) to do the archaeology, but left `pending.py`'s own output
   untouched as instructed.
9. **`regress.py --check` was not run** (needs the corpus and soffice). No claim here is a gate verdict.

---

## Appendix A — every commit touching `app/src/main/java/com/kavopdf/app/engine/` since 15 Nov

79 commits, chronological. `DW` = `DocxWriter.java`, `PW` = `PdfToWord.java`, `TW` = `TxtWriter.java`.
Height-bearing changes relevant to this analysis are marked **◀**.

| sha | date (2026) | files | subject |
|:--|:--|:--|:--|
| `232f622a` | 16 Nov 12:24 | DW,PW | fixer: a table's dark row separator was dropped - per-row tcBorders (kept, 22/30) |
| `5e0af50d` | 16 Nov 16:01 | DW | fixer: a welded cell is lines, not one paragraph - 041122 page spill fixed |
| `32326017` | 17 Nov 11:20 | PW | size: g.size is the text rendering matrix scale, not Tf |
| `0554e8ca` | 17 Nov 11:21 | PW | fixer: table-cell paragraph path - pieces trimmed with the grid… |
| `cf2f9c6f` | 17 Nov 14:35 | DW | fixer 14:33 - the page's advance widths are carried in a face the reader has |
| `e807e049` | 17 Nov 14:58 | DW | fixer: cell-pitch premise disproved; debug probe added |
| `d5ef21df` | 17 Nov 15:04 | DW | fixer: restore cf2f9c6's ARIAL_W engine fix, probe only |
| `65506910` | 17 Nov 15:41 | DW | fix(p2w): a page's own folio is not a row of the table |
| `d6846009` | 17 Nov 16:54 | DW,PW | A page's own folio is not table content |
| `4c4e8749` | 17 Nov 17:05 | DW,PW | revert both folio commits |
| `31076ea7` | 17 Nov 20:12 | DW | bisected the engine: cf2f9c6 regressed seventy-one documents, reverted to 0554e8c |
| `f6ab6874` | 17 Nov 21:12 | DW,PW | **restore the engine to ead0d0e: the only state that reproduces the 15 Nov ranking exactly** |
| `5cd9e338` | 18 Nov 10:55 | PW | DeviceGray images carried out with alpha = luminance |
| `228d9c1f` | 18 Nov 13:47 | DW | fix(engine): continue the flow from the column table's real bottom edge |
| `27eba5fb` | 18 Nov 15:30 | DW | clip table rows that lie below the paper |
| `139599fd` | 18 Nov 19:09 | DW,PW | p2w fixer 19:07: per-row separator stroke (ink, not height) |
| `e70a4e13` | 18 Nov 20:28 | ReadingOrder | not in the shipping path |
| `1f549b87` | 18 Nov 20:29 | ReadingOrder | javadoc only |
| `8e8fdd2f` | 18 Nov 21:12 | ReadingOrder | back to its original |
| `57a05079` | 19 Nov 10:36 | PW | engine: two fixes, each proved on the whole corpus |
| `4147d540` | 19 Nov 11:55 | DW,PW | engine: a justified line is written justified |
| `13518ff9` | 19 Nov 17:00 | DW | engine: a row split into two paragraphs no longer drags the page down |
| `6bff1444` | 19 Nov 18:55 | DW,PW | p2w: emit w:vMerge from spanR |
| `4e61dfd3` | 19 Nov 22:10 | PW | re-cut column row's top edge is the minimum over the columns |
| `ea9dfd71` | 20 Nov 02:29 | DW | a nested table clears the cell's anchor |
| `98e7279e` | 20 Nov 06:21 | TW | txt: end every numeric cell at one end column per table column |
| `c18ae166` | 20 Nov 06:29 | TW | txt: snap a page's numeric paragraph lines onto one end column |
| `0fc8b7e0` | 20 Nov 11:36 | TW | txt: one amount end column per page |
| `49cffd4c` | 20 Nov 13:54 | TW | txt: a figure is measured where its own line was drawn |
| `7112d766` | 21 Nov 00:11 | DW | engine: a layout column's edge is its LEFTMOST start |
| `2d44a3a2` | 21 Nov 09:10 | TW | a line drawn more than once at one place is one line |
| `462353f9` | 21 Nov 11:30 | PW | t02_position: land the uprightIfPageIsUpsideDown patch |
| `477526be` | 22 Nov 19:05 | DW | 18_displacement: land the spacer split |
| `1779a130` | 22 Nov 19:09 | DW | revert 18_displacement spacer split |
| `ff060d4c` | 22 Nov 20:58 | DW | 18_displacement: spend the table gap only where the page has room |
| `98be7c3c` | 22 Nov 22:38 | DW | 18_displacement: the spacer hairline was 20 tw |
| `5beb8b9d` | 23 Nov 02:37 | DW | a page-positioned shape is a run in the paragraph that exists |
| `b7699196` | 23 Nov 11:04 | DW | 00_page_count: land the column-page shape merge |
| `85b8735f` | 25 Nov 02:06 | DW | fixer: foot-band four-site patch |
| `b6bfcb7b` | 25 Nov 22:00 | DW | page-top gap moves from w:before to w:pgMar w:top |
| `11e0e4fc` | 25 Nov 22:58 | DW | Revert "page-top gap…" |
| `9f0a8207` | 26 Nov 02:54 | DW | spend a refused page gap into w:before; charge the 0.75pt row excess only to ruled tables |
| `aa496ebe` | 26 Nov 10:20 | DW | 18_displacement: page-top gap into w:pgMar w:top |
| `ee5a00d6` | 26 Nov 17:47 | DW | gate: restore DocxWriter to 9f0a8207 |
| **`8fb4f503`** | **27 Nov 02:13** | **DW** | **◀ p2w fixer 27nov: table gap spent as w:before (70%), pitch-bound rows declared 10 twips under, gated on 5 pt of room under the row's own text** |
| **`33863086`** | **27 Nov 11:57** | **DW** | **◀ engine: a single-line cell is written at its row's height, because Google lays the cell** |
| `99fefe2a` | 28 Nov 05:58 | TW | txt: hoist a paragraph the model parked at the end |
| `f6814b7a` | 29 Nov 00:07 | DW | engine: cell-before deficit rule scaled by LINE_BASE (18) |
| `b78ac1bf` | 30 Nov 23:03 | DW | engine: revert the cell-before LINE_BASE change (9-doc regression) |
| `4fb03904` | 01 Dec 05:30 | PW | engine: an annotation's words are page text only when a reader paints them |
| `5869af4e` | 01 Dec 11:52 | DW | engine: name DejaVu Serif as Noto Serif |
| `00851c15` | 01 Dec 12:03 | DW | attempt: 60_text_column_right_edge -> lead |
| `925d76b9` | 01 Dec 19:38 | DW | 18_displacement: a single-line cell that fills its row gets half the row as its box |
| `5b0480b2` | 01 Dec 19:41 | DW | revert the 18_displacement foot-box change |
| `b66d1cba` | 01 Dec 20:26 | DW | engine: rename DejaVu Serif to Libre Baskerville |
| `49afd2ea` | 01 Dec 20:28 | DW | Revert "rename DejaVu Serif to Libre Baskerville" |
| `bfc81901` | 02 Dec 22:28 | PW | engine: claim a glyph only when the writer painted it (t12 part A) |
| `89263eab` | 04 Dec 03:18 | DW | ◀ engine: bound a table's cumulative row excess, with a row-class ceiling |
| **`accfd263`** | **04 Dec 14:03** | **DW** | **◀ engine: the pitch rung is a table-level decision (+3 clean, 0 regressions)** |
| `0f1abfc7` | 04 Dec 17:05 | TW | blank lines ka asli cause |
| `5f025c38` | 04 Dec 17:18 | PW | widget appearance text aur superscript marker ab .txt mein |
| `b8447c4a` | 04 Dec 18:04 | TW | ek row ek line - 55.8% se 87.3% |
| `f4fc9555` | 04 Dec 23:13 | PW | p2w: t12 tick is a ZapfDingbats code |
| `ffa91ef0` | 05 Dec 01:46 | TW | p2w fixer 05dec: docx leg scored 243/243 on 80af8cbf |
| `b98fdb5d` | 05 Dec 02:25 | TW | superscript weld |
| `2f2def0e` | 05 Dec 03:41 | PW,TW | push-right "fix" galat tha |
| `1d146cea` | 05 Dec 05:30 | TW | t13: figure ko apni column wali line par bhejo |
| `1c39a802` | 05 Dec 07:34 | TW | line ab page se badi nahi ho sakti |
| `f6ee7153` | 05 Dec 14:46 | TW | column-interleaving fix |
| `727e5623` | 05 Dec 14:48 | TW | Revert "column-interleaving fix" |
| `627669db` | 05 Dec 18:09 | TW | two-column reorder, with a third-column guard |
| `8c2eef47` | 05 Dec 19:03 | TW | drawn marks landed |
| `6fc99307` | 06 Dec 13:46 | TW | t16 modal-edge test relaxes to 0.5 |
| `d36d2731` | 06 Dec 14:08 | TW | weld a lone delimiter back onto its token |
| `74c75c8d` | 06 Dec 14:23 | TW | gverify txt half time-budget |
| `53cf3289` | 06 Dec 17:28 | DW | engine: a ticked checkbox the page DREW is a run at its own column |
| `cbffacea` | 07 Dec 00:15 | DW | 47_margins: a centred line is placed by w:ind, not w:jc |
| `8b85bf6b` | 07 Dec 00:38 | DW | engine: a ticked box is placed by a TAB STOP |
| `eeab1df6` | 07 Dec 03:17 | TW | txt: prose right column passes the modal-edge test at 0.5 |

---

## Appendix B — snapshot bisection (evidence for §2)

`benchmarks/RANKING.csv` as re-committed 57 times. "last rise" = the first snapshot that carries the
document's current value, with the snapshot before it. Snapshots are named by commit; the engine each
table was measured on is in that commit's message.

| document | baseline | last rise: before → after (snapshot commit) |
|:--|--:|:--|
| boq-tender-bill-of-quantities | 7.10 | 0.62 @ `6582e6a7` (26 Nov 20:47) → **41.95 @ `560986db` (27 Nov 20:43)** |
| very-long-single-column-table | 6.87 | 2.38 @ `6582e6a7` → **41.14 @ `560986db`** |
| balance-sheet-and-profit-loss | 6.20 | 0.21 @ `6582e6a7` → **36.69 @ `560986db`** |
| price-list-2col-dense-right-aligned | 2.69 | 2.69 @ `6582e6a7` → **27.89 @ `560986db`** |
| table-across-page-break-repeated-header | 9.41 | 0.53 @ `6582e6a7` → **33.52 @ `560986db`** |
| property-tax-receipt | 10.78 | 0.96 @ `6582e6a7` → **27.45 @ `560986db`** |
| 360_restaurant_menu | 34.43 | 34.43 @ `6582e6a7` → **50.18 @ `560986db`** |
| mutual-fund-statement | 12.05 | 0.21 @ `6582e6a7` → **27.80 @ `560986db`** |
| 41_coloured_headings_white_bg | 0.00 | 2.16 @ `89263eab` (4 Dec 03:18) → **14.14 @ `db0f2c12` (4 Dec 16:35)** |
| form16-part-b | 12.32 | 0.77 @ `6582e6a7` → **26.45 @ `560986db`** |
| 365_recipe_card | 0.02 | 1.30 @ `89263eab` → **13.84 @ `db0f2c12`** |
| bus-timetable-station-left-times-right | 0.27 | 0.27 @ `6582e6a7` → **11.40 @ `560986db`** |
| bank-statement-5-pages | 3.09 | 0.56 @ `6582e6a7` → **14.14 @ `560986db`** |
| price-list-right-aligned-amounts | 1.79 | 1.79 @ `6582e6a7` → **12.37 @ `560986db`** |
| 06_rect_paid_stamp_red_transparent | 0.00 | 6.90 @ `89263eab` → **10.54 @ `db0f2c12`** |
| marksheet-university-consolidated | 16.78 | 0.64 @ `6582e6a7` → **27.14 @ `560986db`** |
| 56_table_indented_from_margin | 0.00 | 4.13 @ `89263eab` → **7.82 @ `db0f2c12`** |
| 79_inr_indian_digit_grouping_table | 0.74 | 0.74 @ `6582e6a7` → **7.77 @ `560986db`** |
| 35_four_typefaces_one_page | 2.19 | 2.19 @ `6582e6a7` → **9.10 @ `560986db`** |
| 03_stamp_vertical_90deg | 16.98 | 16.98 @ `6582e6a7` → **34.38 @ `560986db`** (→ 23.28 @ `53cf3289`) |
| 33_sans_nondefault_body | 4.49 | 4.49 @ `6582e6a7` → **10.73 @ `560986db`** |
| marksheet-subject-left-marks-right | 4.55 | 2.15 @ `89263eab` → **10.71 @ `db0f2c12`** |
| 10_stamp_as_image | 0.00 | 4.68 @ `89263eab` → **5.90 @ `db0f2c12`** |
| 311_fir_police_form | 0.00 | 0.00 @ `6582e6a7` → **5.59 @ `560986db`** |
| eq-display-02 | 4.35 | 4.35 @ `db0f2c12` → **9.54 @ `ffa91ef0` (5 Dec 01:46)** |
| payslip-label-left-amount-right | 5.59 | 5.59 @ `6582e6a7` → **10.47 @ `560986db`** |
| 74_balance_sheet_indented_subitems | 0.03 | 0.03 @ `6582e6a7` → **4.80 @ `560986db`** |
| two-tables-stacked-with-no-gap | 17.20 | 0.77 @ `6582e6a7` → **21.93 @ `560986db`** |

Two transition points carry 21 and 7 rows respectively. Engine commits inside each window:

* `6582e6a7..560986db` → exactly two: **`8fb4f503`**, **`33863086`**. (`560986db`'s own message records
  that the table it replaced was *"82 documents optimistic"*, so this is the first honest full-corpus
  table on the tree after those two commits — not a measurement artefact. The pre-jump values
  0.62 / 2.38 / 0.21 are reproduced exactly by the rung-off engine in `37be1707`.)
* `89263eab..db0f2c12` → exactly one: **`accfd263`**.
* `db0f2c12..ffa91ef0` → `0f1abfc7`, `5f025c38`, `b8447c4a`, `f4fc9555` — `.txt`-side; `eq-display-02`
  left unattributed.

---

## Appendix C — sources read (all in-repo, all committed)

| path | what it established |
|:--|:--|
| `benchmarks/RANKING-BASELINE.csv`, `benchmarks/RANKING.csv` | the 15 Nov and current `share5`, per document |
| `benchmarks/RANKING.csv` history (57 commits) | the transition window per document |
| `benchmarks/RANKING-ARMC-02DEC.csv`, `RANKING-ARMC-02DEC-D4B5ADCF.csv` | the 2 Dec arm tables (cross-check) |
| `benchmarks/p2w.py:873–881, 1359` | `share5` is a **LibreOffice** render |
| `benchmarks/gverify/*.json` | Google check counts and displacement records |
| `tools/p2w-bench/FINDINGS/29NOV-REGRESSIONS-ROOT-CAUSED-84-OF-84-TWO-COMMITS-0530-fixer.md` | per-document XML-diff attribution of all 84, plus the two-commit partition |
| `tools/p2w-bench/FINDINGS/07DEC-RUNG-THREE-FORMS-MEASURED-NONE-LANDABLE-fixer.md` | the three rung guards measured on 15 probes, 07 Dec |
| `tools/p2w-bench/FINDINGS/02DEC-JOINT-REVERT-PAYS-84-DEBT-TO-ZERO-fixer.md` | joint revert: 84 → 0 in LibreOffice, refuted in Google |
| `tools/p2w-bench/FINDINGS/02DEC-ARM-C-PAYS-DEBT-84-TO-31-NOT-LANDED-fixer.md` | cell-fill disable alone: 84 → 31, refuted in Google |
| `tools/p2w-bench/FINDINGS/0001-…patch`, `0002-…patch` | the two written-but-unlanded rung patches |
| `tools/p2w-bench/FIXER-BRIEF.md` §"FIX THE REGRESSIONS FIRST" | the charter's regression rule |
| `app/src/main/java/com/kavopdf/app/engine/DocxWriter.java` @ `9bdb3e46` | the constructs, and their line numbers at HEAD |
