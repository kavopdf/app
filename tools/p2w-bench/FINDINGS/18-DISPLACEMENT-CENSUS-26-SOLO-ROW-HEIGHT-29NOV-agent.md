# The 18_displacement census — every document that fails it and nothing else

**29 Nov 2026 · measurement only · repo `kavopdf/app` cloned `--depth 1` · nothing edited, nothing
built, nothing converted, no Drive call made.**

Engine on disk, computed from this tree with the repo's own function
(`regress.py:74 engine_fingerprint('docx')`): **`f4ce54f257d15f1c`**. Every one of the 206 scored
Google records in `benchmarks/gverify/` carries that same stamp, and so do all 214 records in
`benchmarks/gverify-lo/`. This census is therefore a single-engine census — the mixed-engine caveat
that every earlier count of this class carried (see
`FINDINGS/18-DISPLACEMENT-LEVERAGE-48-IS-A-WEIGHT-NOT-A-COUNT-29NOV.md` §"The counts") no longer
applies, because the store has since been re-measured whole.

---

## 0. The answer

| | |
|---|---|
| documents whose only failing Google check is `18_displacement` | **26** |
| mechanism | **table row height**: the `w:trHeight` pitch the writer declares against the 15-twip (0.75 pt) grid Google lays rows on |
| … of those, whose emitted `.docx` is already faithful in LibreOffice | **16 of 26** — the displacement is created by Google's row layout, not by the writer |
| … of those, whose emitted `.docx` is already wrong locally | **10 of 26** — the engine's own `ROW_RUNG_UNDER_TW = 10` twip under-declaration |
| single highest-leverage fix | the **cumulative 15-twip row snap for unruled tables**, `DocxWriter.java:6601` (inside `DocxWriter.table(...)`, per-row loop; `rowHeightTw` at `:6571`, constants at `:54`/`:56`) |
| measured yield of that fix | **2 documents clean** (`16_right_aligned_amounts_txtpos`, `22_invoice_four_columns_txtpos`, both 41/42 → 42/42 in Google) — the only construct in this repo with a Google-measured 42/42 at this engine |

The honest headline is in row three of that table: **the largest group has no writer-side fix that is
proven to work, and the fix with a proven yield reaches 2 of 26.** Both facts are measurements, not
opinions, and §4–§5 give the numbers.

---

## 1. What the check actually measures

`tools/p2w-bench/verify_google.py:6041-6128`, check 18 inside `compare()`.

- **Quantity**: `dy = g.roy − s.roy`, the run's **baseline origin** projected into reading space
  (`runs()`, `:295-303`). Not the bbox top — that was changed on 27 Nov and the check now measures
  the baseline, so a font-ascent difference between source and substitute face cancels.
- **Sign convention**: `roy` is a PyMuPDF device y, which grows **downwards**. So `med_dy > 0` means
  the Google render sits **lower** on the page than the source; `med_dy < 0` means it sits **higher**.
- **Axis**: vertical only. `dx` is computed (`med_dx`) and never scored (`:6122-6124`).
- **Tolerance** (`_tol()`, `:6071`): `clamp(0.35·size, 1.5, 4.5)` pt per run.
- **A page fails** (`:6091-6103`) when `n_out > max(2, ceil(0.05·n))`, **or** `n_out == n` (the page
  moved as a block), **or** `max(|dy|/tol) > TAIL_FACTOR = 2.0` (`:6077`). Upright runs only
  (`|sin angle| ≤ 0.02`).
- **What it stores** (`:6126`): `(0, len(bad_pages), not bad_pages, {med_dy, worst_dy, med_dx,
  bad_pages, runs_matched})`. Note the **first element is a hard-coded `0`**, not a count — so the
  `source=` field of this check carries no information at all, and `render=` is the count of bad
  pages. That is what `source: 0, render: 1` means in `benchmarks/gverify-lo/*.json`.
- **`med_dy` is reported and never scored.** The document fails on the *count* of runs outside the
  tolerance, so a document with `med_dy +0.9` fails while a document with `med_dy −7.7` may look
  worse than it is. Every number in this file that steers a decision is a median; none of them is
  what the check judged.

Consequence for this census: the store records `med_dy`, `worst_dy`, `med_dx`, `bad_pages` and
`runs_matched` — **it does not record `n_out`, the per-run dy list, or which clause fired.** §6 says
what therefore cannot be determined.

---

## 2. The population

### 2.1 The solo set: 26

Predicate: `benchmarks/gverify/*.json` with `status == "ok"` and `failed == ["18_displacement"]`.
214 records, 206 scored, 8 `page_count_refused` (and those 8 are the only records not on this
engine's fingerprint).

The class has **moved from 20 to 26** since the 07:13 finding on 29 Nov
(`FINDINGS/18-DISPLACEMENT-LEVERAGE-48-IS-A-WEIGHT-NOT-A-COUNT-29NOV.md` reported 20 solo, 6 of them
on the current engine). The difference is a re-measure, not a regression in one direction:

- **left the set (4 of the 20)** — `74_balance_sheet_indented_subitems` is now fully CLEAN
  (`failed: []`, `bad_pages: []`, measured 04:18); `bus-timetable-station-left-times-right` now fails
  only `46_text_crossing_rule` (`med_dy` +1.1, passes 18); `35_four_typefaces_one_page` moved to
  `18`+`59`; `balance-sheet-two-columns-of-figures` moved to `18`+`60`.
- **entered the set (10), all re-measured between 02:26 and 04:30 on 29 Nov on this engine**:
  `325_demat_holdings_statement`, `342_packing_list`, `351_omr_answer_sheet`, `362_price_list_dense`,
  `73_marksheet_subject_marks_grade`, `79_inr_indian_digit_grouping_table`,
  `gst-invoice-3line-items`, `landscape-page-inside-portrait-document`,
  `marksheet-subject-left-marks-right`, `marksheet-university-consolidated`.

  20 − 4 + 10 = 26, which is the count in the store.

**Any count of this class is a count at a moment.** 26 is the count in the committed store today, on
the engine on disk.

### 2.2 `classpick.py --leverage` still prints a weight

`python3 classpick.py --leverage` this session prints:

```
18_displacement                53.2
60_text_column_right_edge      17.1
59_shape_anchor                16.0
...
     26  18_displacement
     12  18_displacement, 59_shape_anchor
      8  18_displacement, 60_text_column_right_edge
```

The shape lines agree with this census (26 / 12 / 8). The **53.2 is not 53 documents**: `clean_leverage()`
(`classpick.py:214`) sums `1.0/len(failed)` over the whole store, so a document failing five checks
contributes 0.2. 53.2 = 26 solo + 105 documents sharing the failure. Read it as a ranking.

### 2.3 The companion set: 59

Documents failing `18_displacement` **together with** `59_shape_anchor` and/or
`60_text_column_right_edge`:

| failing set | documents |
|---|---:|
| `{18, 59}` exactly | 12 |
| `{18, 60}` exactly | 8 |
| `{18, 59, 60}` exactly | 1 |
| `18` + `59` and/or `60` + at least one other check | 38 |
| **total** | **59** |

Cross-tabbed against the LibreOffice side of the same `.docx`
(`benchmarks/gverify-lo/*.json`, `18_displacement.ok`):

| cluster | LO passes 18 | LO fails 18 |
|---|---:|---:|
| with `59` | 20 | 10 |
| with `60` | 13 | 7 |
| with both | 6 | 3 |

So the companion cluster behaves like the solo set: about two thirds of it is a Google-only
displacement. **This census analyses the solo set** (that is what "become CLEAN" means); the
companion set is counted here because the brief asked for it, and it is not grouped below.

### 2.4 The corpus-wide cross-tab, which is the strongest single fact in this file

Over the 206 documents that carry both a Google and a LibreOffice verdict on the same emitted `.docx`
at engine `f4ce54f2`:

| | LO passes 18 | LO fails 18 |
|---|---:|---:|
| **Google passes 18** | 86 | 9 |
| **Google fails 18** | **69** | 42 |

- 111 documents fail `18_displacement` in Google; **69 of them (62 %) pass it in LibreOffice on the
  identical bytes.** For those the displacement does not exist in the writer's output.
- **42 fail in both.** These are the ones an engine change can be judged against.
- **9 pass in Google and fail in LibreOffice** — the two renderers disagree in both directions, so a
  change tuned to LibreOffice can regress Google. This is the mechanical reason the repo's gate uses
  LibreOffice while the target is Google, and it is why every yield in this file is stated in Google
  documents, not in checks moved.

---

## 3. The 26, per document

Every row is read from the two committed stores for the same document, same engine, same `.docx`:
`G` = `benchmarks/gverify/<doc>.json` → `displacement`; `LO` = `benchmarks/gverify-lo/<doc>.json` →
`checks["18_displacement"]`. `src pages` and `table rows` are from `benchmarks/DISP-TABLE.csv`
(`src_pages`, `docx_table_rows`); `row pitch` is that file's `declared_row_pt`, which is the
**page's own row pitch**, and it agrees with the per-document pitch measured in
`FINDINGS/29NOV-18DISPLACEMENT-AGENT-A.md` §3.1 on 11 of 11 overlapping documents, with two
exceptions noted in §6.

`med_dx` is ≤ 0.5 pt on all 26 — **the class is purely vertical, with no exceptions in this
population.** `bad_pages` is `[0]` (page 1) on 25 of 26; the one exception is
`landscape-page-inside-portrait-document`, `[1]` (page 2), the only multi-page document in the set
(3 source pages).

### A. The 16 whose emitted .docx is faithful in LibreOffice (`18` PASS locally, FAIL in Google)

| document | G med_dy | G worst | G med_dx | G bad_pages | runs | LO 18 | LO med_dy | LO worst | LO bad_pages | src pages | table rows | row pitch pt |
|---|---:|---:|---:|---|---:|---|---:|---:|---|---:|---:|---:|
| `403_crossword_puzzle` | -10.4 | 12.6 | -0.1 | [0] | 27 | PASS | +0.0 | 2.4 | [] | 1 | 7 | 11.0 |
| `320_balance_sheet_statutory` | +7.2 | 16.2 | -0.3 | [0] | 73 | PASS | +0.3 | 0.8 | [] | 1 | 21 | 14.0 |
| `362_price_list_dense` | -5.3 | 7.6 | -0.2 | [0] | 257 | PASS | +0.0 | 2.9 | [] | 1 | 29 | 8.4 |
| `73_marksheet_subject_marks_grade` | -4.1 | 5.4 | -0.1 | [0] | 64 | PASS | +0.0 | 0.8 | [] | 1 | 9 | 19.0 |
| `22_invoice_four_columns_txtpos` | -3.6 | 6.3 | -0.4 | [0] | 71 | PASS | +0.0 | 0.5 | [] | 1 | 16 | 19.0 |
| `72_bank_statement_no_rules_right_amounts` | -3.0 | 5.2 | -0.1 | [0] | 80 | PASS | +0.0 | 0.8 | [] | 1 | 18 | 17.0 |
| `70_magazine_drop_cap_photo_caption` | +2.9 | 3.1 | -0.1 | [0] | 24 | PASS | +0.1 | 0.6 | [] | 1 | 0 | — |
| `price-list-2col-dense-right-aligned` | +2.9 | 5.9 | -0.3 | [0] | 253 | PASS | +1.2 | 2.3 | [] | 1 | 41 | 16.4 |
| `16_right_aligned_amounts_txtpos` | -2.8 | 4.6 | -0.1 | [0] | 64 | PASS | +0.0 | 0.0 | [] | 1 | 13 | 19.0 |
| `341_shipping_manifest` | +2.4 | 21.4 | +0.2 | [0] | 304 | PASS | +0.4 | 0.4 | [] | 1 | 25 | 13.0 |
| `30_mixed_font_sizes_one_baseline_txtpos` | +2.3 | 4.2 | -0.2 | [0] | 38 | PASS | +0.0 | 0.7 | [] | 1 | 6 | 18.0 |
| `325_demat_holdings_statement` | +2.2 | 7.9 | +0.1 | [0] | 84 | PASS | +0.4 | 1.0 | [] | 1 | 12 | 15.0 |
| `79_inr_indian_digit_grouping_table` | -2.1 | 3.7 | -0.2 | [0] | 48 | PASS | +0.0 | 0.7 | [] | 1 | 5 | 20.0 |
| `351_omr_answer_sheet` | +1.2 | 3.8 | -0.4 | [0] | 66 | PASS | -0.7 | 0.7 | [] | 1 | 15 | 14.0 |
| `303_discharge_summary` | +0.9 | 3.1 | -0.4 | [0] | 45 | PASS | +0.3 | 1.0 | [] | 1 | 5 | 15.0 |
| `342_packing_list` | +0.4 | 3.0 | -0.4 | [0] | 51 | PASS | -0.6 | 1.7 | [] | 1 | 5 | 16.0 |

LibreOffice reads `|med_dy| ≤ 1.2 pt` and **zero bad pages** on all sixteen, against Google's
−10.4 to +8.0 pt on the same files. Thirteen of them are within 0.4 pt of the source; the three
above that are `price-list-2col-dense-right-aligned` (+1.2), `351_omr_answer_sheet` (−0.7) and
`342_packing_list` (−0.6) — all still far inside `18`'s own tolerance.

### B. The 10 whose emitted .docx is already wrong in LibreOffice (`18` FAIL locally too)

| document | G med_dy | G worst | G med_dx | G bad_pages | runs | LO 18 | LO med_dy | LO worst | LO bad_pages | src pages | table rows | row pitch pt |
|---|---:|---:|---:|---|---:|---|---:|---:|---|---:|---:|---:|
| `table-inside-two-column-page` | +8.0 | 69.2 | -0.5 | [0] | 64 | FAIL | -7.7 | 87.5 | [0] | 1 | 7 | 19.0 |
| `table-with-no-header-row` | +0.7 | 4.0 | +0.1 | [0] | 215 | FAIL | -5.0 | 101.5 | [0] | 1 | 26 | 18.0 |
| `306_clinical_protocol_synopsis` | -0.4 | 6.6 | +0.2 | [0] | 75 | FAIL | -4.3 | 4.7 | [0] | 1 | 20 | 17.0 |
| `eway-bill` | -3.4 | 5.2 | +0.2 | [0] | 129 | FAIL | -4.0 | 7.1 | [0] | 1 | 24 | 18.0 |
| `marksheet-university-consolidated` | -0.6 | 2.6 | +0.2 | [0] | 164 | FAIL | -3.5 | 7.5 | [0] | 1 | 21 | 18.0 |
| `marksheet-subject-left-marks-right` | -3.5 | 6.3 | -0.1 | [0] | 109 | FAIL | -2.6 | 4.1 | [0] | 1 | 20 | 16.0 |
| `two-tables-stacked-with-no-gap` | -1.2 | 2.9 | +0.4 | [0] | 72 | FAIL | -2.5 | 5.5 | [] | 1 | 13 | 18.0 |
| `landscape-page-inside-portrait-document` | -1.6 | 3.1 | +0.5 | [1] | 124 | FAIL | -1.0 | 4.5 | [1] | 3 | 11 | 18.0 |
| `gst-invoice-3line-items` | -2.5 | 3.5 | -0.2 | [0] | 106 | FAIL | -0.5 | 2.5 | [0] | 1 | 13 | 18.0 |
| `71_invoice_space_aligned_no_rules` | +1.1 | 6.7 | +0.1 | [0] | 72 | FAIL | +1.5 | 23.6 | [0] | 1 | 14 | 18.0 |

**Sign agreement between the two renderers on these ten: 8 of 10.** The two flips are
`table-inside-two-column-page` (Google +8.0, LibreOffice −7.7) and `table-with-no-header-row`
(Google +0.7, LibreOffice −5.0). Earlier work reported a much worse agreement
(`FINDINGS/18_dA-03-18-DISPLACEMENT-FOUR-SHAPES-28NOV-agent.md`: r = −0.162, 7 of 19 sign flips) —
that was measured at engine `a05b20eb`; on this engine, on this store, the two sides agree on sign
for eight of the ten.

---

## 4. Mechanisms

Four mechanisms, all of them a row's height or a row's position, and nothing else: `med_dx` ≤ 0.5 pt
on all 26 rules out a horizontal construct, and 25 of 26 are single-page with `bad_pages [0]`, which
rules out the page-top `w:before` construct for them (`sectPrXml` writes `w:pgMar w:top="0"`,
`DocxWriter.java:2454`; Google drops space-before at a page top — measured, 55.15 pt asked, 0.33
rendered).

### M1 — Google re-quantises a declared row height onto its 15-twip grid (16 documents)

**Documents**: the whole of table A — `403_crossword_puzzle`, `320_balance_sheet_statutory`,
`362_price_list_dense`, `73_marksheet_subject_marks_grade`, `22_invoice_four_columns_txtpos`,
`72_bank_statement_no_rules_right_amounts`, `70_magazine_drop_cap_photo_caption`,
`price-list-2col-dense-right-aligned`, `16_right_aligned_amounts_txtpos`, `341_shipping_manifest`,
`30_mixed_font_sizes_one_baseline_txtpos`, `325_demat_holdings_statement`,
`79_inr_indian_digit_grouping_table`, `351_omr_answer_sheet`, `303_discharge_summary`,
`342_packing_list`.

**The measurement that proves it**: on each of these, `benchmarks/gverify-lo/<doc>.json` reports
`18_displacement.ok = true` with `render = 0` bad pages and `|med_dy| ≤ 1.2 pt`, while
`benchmarks/gverify/<doc>.json` reports `failed = ["18_displacement"]` on the *same emitted bytes*.
The writer's geometry is right; a renderer that honours `w:trHeight` reproduces the page; Google does
not.

**The law Google lays rows by** (fitted in `FINDINGS/18-DISPLACEMENT-LEVERAGE-48-IS-A-WEIGHT-NOT-A-COUNT-29NOV.md`
on five worked instances, all of them in this set — `320`, `306`, `16`, `22`, `303`):

```
laid = 0.75 * round(d / 0.75) + 0.75     (the row carries a horizontal rule)
laid = 0.75 * round(d / 0.75)            (the row carries none)
```

with `d` the declared `w:trHeight` in points. Measured points: `d = 14.00 → 15.00` (320 T1, 306 T2),
`d = 13.00 → 13.50` (320 T2), `d = 16.50 → 17.25` (306 T1), `d = 19.00 → 18.75` (16, 22). A pitch
that is not on the 0.75 pt grid cannot be declared exactly, and the residual accumulates down the
table because each row is re-quantised independently.

**Why one constant does not fix the group**: the residual's sign is set by whether the pitch rounds
up or down, so `19.00 pt` accumulates upward (16, 22: `med_dy` −2.8, −3.6) while `14.00 pt`
accumulates downward (320: +7.2) — both inside this one group. That is also why the fitted
`shift = 0.961·gap − 0.58` model was refuted on 28 Nov
(`FINDINGS/18-DISPLACEMENT-SPACER-MODEL-REFUTED-DRIFT-IS-THE-LEAD-28NOV-fixer.md`): it was fitted at
engine `b7699196` and the exact-line spacer delivers 22.9 % of its ask at this engine, not 3.9 %.

**Code site that would have to change**: `app/src/main/java/com/kavopdf/app/engine/DocxWriter.java`,
method `table(StringBuilder sb, PdfToWord.Table t, Ctx ctx)` (`:6011`), per-row loop — the declared
height `int rowHeightTw = Math.max(rowTwHere, rowLineTw);` at **`:6571`**, the rung at **`:6601`**, the
emission `<w:trHeight w:val=… w:hRule="atLeast"/>` at **`:6687-6688`**. Constants
`ROW_RUNG_UNDER_TW = 10` (`:54`), `FOOT_ROOM_MIN_TW = 100` (`:56`), `SPACER_SPEND_FRAC = 0.70f`
(`:58`), `LINE_BASE = 0.8f` (`:220`).

**Sub-case, one document**: `70_magazine_drop_cap_photo_caption` emits **no table at all** (0
`<w:tc>`; `docx_table_rows = 0`, confirmed by the cell census in
`FINDINGS/18dA-03-CELLBEFORE-CENSUS-29NOV-relay.md` §1: *"emits no table at all (0 `<w:tc>`)"*). Its
Google reading is a **near-constant +2.9 / worst 3.1** across 24 runs, and LibreOffice reads
+0.1/0.6. It is a page-level constant with no table in it — the row construct cannot be its
mechanism. It belongs to M1 only in the sense that the bytes are faithful and Google moves them.

### M2 — the engine's own −0.50 pt/row under-declaration (`ROW_RUNG_UNDER_TW`) (4 measured, 6 more consistent)

**Documents with a measured per-row staircase**: `306_clinical_protocol_synopsis`, `eway-bill`,
`table-with-no-header-row`, `two-tables-stacked-with-no-gap`.

**The measurement that proves it** — `FINDINGS/29NOV-18DISPLACEMENT-AGENT-A.md` §3.2, measured on
this engine, reading the emitted `word/document.xml` and the per-run dy of the LibreOffice render:

| document | source pitch | declared `w:trHeight` | modal per-row dy | LO runs out (budget) |
|---|---:|---|---:|---:|
| `306_clinical_protocol_synopsis` | 17.00 | **16.50** (330 tw) | **−0.50** × 10 rows | 61 (4) |
| `eway-bill` | 18.40 | 17.50 ×11 / 18.50 ×7 | **−0.50** (12 of 21 steps) | 84 (7) |
| `table-with-no-header-row` | 18.40 | 17.50 ×16 / 18.50 ×10 | **−0.50** (20 of 49 steps) | 156 (11) |
| `two-tables-stacked-with-no-gap` | 18.40 | 17.50 ×7 / 18.50 ×5 / 19.50 ×1 | **−0.50** (8 of 15 steps) | 34 (4) |

`−0.50 pt = 10 tw = ROW_RUNG_UNDER_TW` to the twip (`DocxWriter.java:54`, applied `:6601`). The
documented per-run sequence on `306` is monotone: `+0.34, −0.16, −0.66, −1.16, −1.66, −2.16, −2.66,
−3.16, −3.66, −4.16, −4.66` — ten rows, exactly −0.50 each.

**Six more documents are consistent with the same construct but were not measured per row**:
`marksheet-university-consolidated`, `marksheet-subject-left-marks-right`, `gst-invoice-3line-items`,
`landscape-page-inside-portrait-document`, plus the two in M3 below. The consistency test: a
−0.50 pt/row ramp over the rows above the median run predicts a LibreOffice median of
`−0.50 × rows/2`. Measured against that:

| document | rows | LO med_dy | model `−0.50·rows/2` | residual |
|---|---:|---:|---:|---:|
| `306_clinical_protocol_synopsis` | 20 | −4.3 | −5.00 | +0.70 |
| `two-tables-stacked-with-no-gap` | 13 | −2.5 | −3.25 | +0.75 |
| `table-with-no-header-row` | 26 | −5.0 | −6.50 | +1.50 |
| `marksheet-university-consolidated` | 21 | −3.5 | −5.25 | +1.75 |
| `landscape-page-inside-portrait-document` | 11 | −1.0 | −2.75 | +1.75 |
| `eway-bill` | 24 | −4.0 | −6.00 | +2.00 |
| `marksheet-subject-left-marks-right` | 20 | −2.6 | −5.00 | +2.40 |
| `gst-invoice-3line-items` | 13 | −0.5 | −3.25 | +2.75 |
| `table-inside-two-column-page` | 7 | −7.7 | −1.75 | **−5.95** |
| `71_invoice_space_aligned_no_rules` | 14 | +1.5 | −3.50 | **+5.00** |

Seven of ten land within +0.7 … +2.8 pt of the model — the model over-predicts by roughly a third,
which is what a rung that only fires where `footRoom` passes (`:6593-6600`) should do. The last two
rows of that table are the two documents the model does not describe, and they are M3.

**The refutation that matters, and it is measured on this engine**: on `306`, Google reads
`med_dy −0.4 / worst 6.6` while LibreOffice reads −4.3 / 4.7. **Google is *more* faithful to the page
than LibreOffice is on the document the rung shortens most.** So removing the rung on `306` buys a
LibreOffice improvement and a Google change of about zero. That is the strongest evidence against
M2 being a paying fix, and it is why M2 ranks below M1.

**Code site**: the same loop — `DocxWriter.java:6601`
(`if (pitchBinds && footRoom && rowHeightTw > ROW_RUNG_UNDER_TW) rowHeightTw -= ROW_RUNG_UNDER_TW;`),
constant at `:54`.

### M3 — gross row-height / placement error, not the rung (2 documents)

**Documents**: `table-inside-two-column-page`, `71_invoice_space_aligned_no_rules`.

**The measurements**:
- `table-inside-two-column-page` declares its rows at **67.95 pt** against a source pitch of
  **11.80 pt** — 5.8× the page's own row (`FINDINGS/29NOV-18DISPLACEMENT-AGENT-A.md` §3.1). Both
  renderers see it and they disagree on sign: LibreOffice −7.7 / worst **87.5**, Google +8.0 / worst
  **69.2**. A 87.5 pt error is not a rung; it is a row placed at the wrong height.
- `71_invoice_space_aligned_no_rules` has a LibreOffice modal step of **+16.00 pt** and 29 of 72 runs
  out (Google `worst_dy` 6.7). Its median is small in both renderers (+1.1 / +1.5) and its worst is
  large — a few grossly placed runs, not a ramp.

**Code site**: `DocxWriter.table(...)`, the row's height source — `rowTwHere`/`rowLineTw` feeding
`:6571`, and for the nested/column case the cell placement at `:6869-6940` (`cellBaseY`, `yOf`,
`wantPt`) — plus `PdfToWord.buildRowTable(List<List<Line>> rows, int from, int to)` (`:9378`), whose
`t.rowEdge` / `t.rowTopPt` (`:9502`) are the edges this height is computed from.

### M4 — page geometry: a landscape page inside a portrait document (1 document)

**Document**: `landscape-page-inside-portrait-document`. The only multi-page document in the set
(3 source pages), the only one whose bad page is not page 1 (`bad_pages [1]`, i.e. page 2), and the
only one where both renderers fail on the same page with the same small magnitude
(LibreOffice −1.0 / 4.5, Google −1.6 / 3.1).

**The measurement**: `bad_pages = [1]` in both stores, on the page whose page format differs from
its neighbours'. A section-format error, not a row-pitch error — a wrong page height or top margin on
the landscape section shifts every baseline on that page by one constant, which is exactly the
signature (−1.0 with `worst` 4.5 on 124 runs).

**Code site**: `DocxWriter.sectPrXml(float wPt, float hPt, int cols, float gapPt)` (`:2445`;
`w:pgMar w:top="0"` at `:2454`, the section's `w:pgSz` and orientation written there), not the row
loop.

**Counts**: M1 16 + M2 4 (measured) + M2-consistent 4 + M3 2 + M4 1 = 27, which is one too many
because `landscape-page-inside-portrait-document` is counted in both the M2-consistent list and M4.
Distinct: **M1 16, M2 4 measured + 3 more consistent (`marksheet-university-consolidated`,
`marksheet-subject-left-marks-right`, `gst-invoice-3line-items`), M3 2, M4 1 = 26.**

---

## 5. Ranking, and the one fix to attempt

### By documents that would become CLEAN if the mechanism were fixed

| rank | mechanism | docs in set | documents proven clean by a fix of it | evidence |
|---:|---|---:|---:|---|
| 1 | **M1 — Google re-quantises the declared row height** | 16 | **2** (`16`, `22`) | Google renders, 29 Nov, both 41/42 → **42/42** |
| 2 | M2 — the engine's −0.50/row rung | 4 (+3 consistent) | 0 on this engine; 1 elsewhere (`74`, already clean) | 27 Nov `303` 46/47 → 47/47, but `74` is now clean without it and `306` shows Google reading −0.4 while LO reads −4.3 |
| 3 | M3 — gross row height / placement | 2 | 0 | no construct proposed; each is a different arithmetic error |
| 4 | M4 — landscape section geometry | 1 | 0 | no construct proposed |

### The fix worth attempting first

**Replace the fixed 10-twip rung with a cumulative 15-twip snap, for unruled tables only, at
`DocxWriter.java:6601`.** The patch is already written and applies clean at this HEAD:
`FINDINGS/18-DISPLACEMENT-UNRULED-15TWIP-SNAP-29NOV.patch` (47 lines, one file).

```
desired = rowHeightTw + drift;   snap = 15 * round(desired / 15);
drift  += rowHeightTw - snap;    rowHeightTw = snap;      // floored at the type's own line
```

**Why this one and not the others:**

1. **It is the only construct in this repository with a Google-measured 42/42 at this engine.** On
   29 Nov, in Google, through Drive:

   | document | before | after |
   |---|:--|:--|
   | `16_right_aligned_amounts_txtpos` | 41/42, `med_dy` −2.8, `worst_dy` 4.6, `n_out` 24/4 | **42/42**, `med_dy` −1.3, `worst_dy` 1.8, **`n_out` 0/4** |
   | `22_invoice_four_columns_txtpos` | 41/42, `med_dy` −3.6, `worst_dy` 6.3, `n_out` 41/4 | **42/42**, `med_dy` −2.0, `worst_dy` 3.1, **`n_out` 0/4** |

   Two documents go from failing one check to CLEAN, and they are 2 of the 26.
2. **It is the only row construct that has been measured not to cost another check.** The same
   arithmetic applied to a *ruled* table (`320`) solves `18` (`worst_dy` 2.8, `bad_pages []`) and
   **loses more than it buys**: 46/47 → 45/47, with `46_text_crossing_rule` and `59_shape_anchor`
   both failing (`FINDINGS/18-displacement-DITHER-CLOSES-18-BUT-COSTS-46-AND-59-28NOV-relay.md`). The
   unruled form has no rules to strand and gives up 5 tw (0.25 pt) a row instead of 20 tw.
3. **It is not gate-blocked by its own measurement — only by a stale table.** `regress.py --check`
   reports *"docx: no document got worse"* and *"txt: no document worse than baseline"* on the patched
   engine and `google-safe` passes; the commit is refused because `benchmarks/RANKING.csv` was scored
   on a different engine. Checked this session: `benchmarks/STATE.json` carries no usable engine stamp
   at all (its `engine` field is a git error string, `ran_at 2026-11-28T01:19`), so the stamp must be
   re-taken before the patch can land.
4. **It attacks the mechanism that owns 62 % of the class.** M1 is the group where the writer's bytes
   are already right; the only way to move those documents is to declare the row on the grid Google
   will lay it on, and the snap is the only construct that does so against the *accumulated* error
   rather than one row at a time.

**What it is worth, stated honestly: 2 documents, not 16.** The snap only fires on an unruled table
whose pitch is off the 15-twip grid. The store does not record which documents have ruled tables
(§6), so the reachable population inside M1 is **not determinable from the store**; 16 and 22 are the
two that were measured, and the three other solo documents whose names assert no rules
(`71_invoice_space_aligned_no_rules`, `72_bank_statement_no_rules_right_amounts`,
`two-tables-stacked-with-no-gap`) are candidates on the strength of their names, not on a
measurement. `gst-invoice-3line-items` is not one of them: the similarly-named
`gst-invoice-horizontal-rules-only` is a different document, and it fails six checks, not one.

### The measurement that would falsify it

1. **Already run, per document**: re-render `16` and `22` through Google with the patch and read
   `18_displacement` from the store. If either returns `n_out > max(2, ceil(0.05·n))` the snap is not
   their mechanism. Both returned 42/42 on 29 Nov.
2. **The confinement test, one Google round trip**: apply the patch and render a document whose table
   **is** ruled and whose pitch is off the grid — `320_balance_sheet_statutory` (pitch 14.00, 21 rows)
   is the canonical one. The `!ruledTable` guard means it must be **byte-identical** in
   `word/document.xml` and must not move in Google. If `320` moves, the construct is not confined to
   the unruled path and the change is wrong.
3. **The trade test, the one that has caught this family before**: after the patch, does any of the 26
   gain a *new* failing check — `46_text_crossing_rule` or `59_shape_anchor`? The ruled dither
   produced exactly that on `320`. A document that trades `18` for `46` is not clean.
4. **The law test**: pick an unruled table whose pitch **is** on the grid (15.00, 18.00, 20.00 pt —
   `325_demat_holdings_statement` at 15.00, `marksheet-university-consolidated` at 18.00,
   `79_inr_indian_digit_grouping_table` at 20.00). `laid = 15·round(d/15)` predicts the snap is a
   no-op there. If one of those still shows a monotone dy ramp in Google, the law is incomplete and
   the snap is only half the construct.

---

## 6. What is not determinable from the store

Stated plainly rather than guessed:

1. **Which clause failed each document.** The check fails on `n_out > max(2, ceil(0.05·n))`, on
   `n_out == n`, or on `max(|dy|/tol) > 2.0` (`verify_google.py:6091-6103`). The store records
   `bad_pages`, `med_dy`, `worst_dy`, `med_dx` and `runs_matched` — **not `n_out`, not the per-run dy
   list, not the clause**. `worst_dy` bounds the tail clause only loosely, because the tolerance
   depends on the run's size, which is not stored.
2. **Constant shift versus scale/accumulation, per document.** For the 4 documents in M2 and the 4 in
   M1 that were fitted per row (`320`, `306`, `16`, `22`, `303`, `71`, `403`, `eway-bill`) the answer
   is a measurement and is quoted above. For the other 18, `worst_dy / |med_dy|` is a weak signature
   only, and I have not used it to assign a mechanism.
3. **Which tables are ruled.** The corpus `.docx` files are not in the repository (`find . -name
   '*.docx'` returns nothing outside findings), so `t.ruled` cannot be read per document, and neither
   `benchmarks/DISP-TABLE.csv` nor either store records it. The only two documents whose ruled flag is
   established by measurement are `16` and `22` (unruled — the `!ruledTable` patch worked on them).
4. **The number of rows per table for the 10 documents that entered the set on 29 Nov.** Their
   `docx_table_rows` comes from `benchmarks/DISP-TABLE.csv`, a 24 Nov artifact; it agrees exactly with
   the per-document row counts measured in `29NOV-18DISPLACEMENT-AGENT-A.md` §3.1 on all 11
   overlapping documents, so it is used here, but it was not re-derived this session.
5. **Two `declared_row_pt` disagreements.** `DISP-TABLE.csv` gives `403_crossword_puzzle` 11.0 pt
   against the 22.00 pt pitch measured in §3.1 of the 29 Nov agent finding, and
   `table-inside-two-column-page` 19.0 against 11.80. The file's column is a median row pitch; both
   documents have more than one table or more than one pitch. The per-document measurements are used
   in the text and the CSV value in the table, and the two are marked where they differ.
6. **`LINE_BASE = 0.8 em` against "Google's 0.31 em".** This is repeated in two findings
   (`18-DISPLACEMENT-SPACER-MODEL-REFUTED-DRIFT-IS-THE-LEAD-28NOV-fixer.md:78` and
   `18PRIZE-AND-61RANK-RESULTS-RESCUED-THEIR-FILES-NEVER-EXISTED-28NOV-fixer.md:38`) as the best
   remaining lead. Both trace to a **self-report in `RUN.json`**, and both files say so. The string
   `0.31 em` appears in no measurement file in the repository, and the measurement in this census is
   against it: 16 of 26 documents place their baselines to ≤ 1.2 pt in a renderer that uses
   `LINE_BASE` for its own arithmetic, which is not what a 0.49 em (≈ 4 pt at 8 pt type) systematic
   baseline error would produce. **Not determinable from the store; not used in the ranking.**

---

## 7. Reproduce

```bash
git clone --depth 1 https://github.com/kavopdf/app /scratch/work/CS
cd /scratch/work/CS

# the engine the whole store is stamped with
python3 -c "import sys;sys.path.insert(0,'tools/p2w-bench');import regress;print(regress.engine_fingerprint('docx'))"
# -> f4ce54f257d15f1c

# the solo set, the companion set, and the Google-vs-LibreOffice cross-tab
python3 - <<'EOF'
import json,glob
solo=[];pair={}
cross={}
for f in glob.glob('benchmarks/gverify/*.json'):
    d=json.load(open(f))
    if d.get('status')!='ok': continue
    s=set(d['failed'] or []); n=d['name']
    try: lo=json.load(open('benchmarks/gverify-lo/%s.json'%n))['checks']['18_displacement']['ok']
    except Exception: lo=None
    if lo is not None:
        cross[('18_displacement' not in s, lo)]=cross.get(('18_displacement' not in s,lo),0)+1
    if s=={'18_displacement'}: solo.append(n)
    if '18_displacement' in s and (s&{'59_shape_anchor','60_text_column_right_edge'}):
        pair[len(s)]=pair.get(len(s),0)+1
print('solo',len(solo)); print('pair-shapes',pair); print('(G-pass,LO-pass)',cross)
EOF

python3 tools/p2w-bench/classpick.py --leverage     # the shapes block; 53.2 is a weight
```

The per-document mechanism evidence is in `FINDINGS/29NOV-18DISPLACEMENT-AGENT-A.md` §3.1–§3.2
(the twenty documents measured on this engine, with the emitted `w:trHeight` and the per-row dy) and
`FINDINGS/18dA-03-CELLBEFORE-CENSUS-29NOV-relay.md` (1,642 accepted cells, 0 fallback cells, the
deficit rule overwriting 758 of them by a median +3.15 pt).
