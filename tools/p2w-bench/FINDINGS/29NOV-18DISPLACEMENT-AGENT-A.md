# `18_displacement`, root-caused across the documents that fail it and nothing else — the mechanism is a per-row vertical residual in the emitted `w:trHeight`, and the honest yield is 1–3 documents, not 47

**29 Nov 2026 · read-only investigation · repo `kavopdf/app` cloned `--depth 1` at HEAD
`1b04b0523b25b1cc5985008b7538df79b8f24121` (2026-11-29 01:43:27 +0000) · docx engine fingerprint
`f4ce54f257d15f1c` (`regress.py:73 engine_fingerprint('docx')`) · engine compiled on this pod
(`build-engine.sh`, 38 s) · the corpus fetched whole (`corpus-fetch.sh`: *214 PDFs, 213 scored, 0 missing*) ·
all 20 solo documents converted and re-rendered · **no engine file edited, nothing committed, nothing pushed,
nothing deleted.**

Every number in this file was produced by a script on this pod reading a file on this pod, except where it is
explicitly marked **PRIOR** (a measurement already committed in `FINDINGS/`) or **GOOGLE (store)** (the
committed Google verdict in `benchmarks/gverify/*.json`). §7 states exactly which link in the chain could not
be measured this session and why.

---

## 0. The answer in one paragraph

**The mechanism is a per-row vertical residual, not a per-document offset.** The writer declares each table
row's height in twips at (or a fixed 10 tw under) the page's own row pitch — `DocxWriter.java:6571`
(`rowHeightTw`) and `:6601` (`rowHeightTw -= ROW_RUNG_UNDER_TW`, constant at `:54`), emitted at `:6687` — and
places the cell's baseline inside that row with `w:before = LINE_BASE * (rowHeightTw - cellBoxTw)`
(`DocxWriter.java:7010-7020`, `LINE_BASE = 0.8f` at `:220`). The whole model is exact **only if the renderer
lays the row at exactly the declared `w:trHeight`.** LibreOffice does, to 0.01 pt; Google does not, and lays
each row a small constant off the declaration. Because the error is *per row* and the same sign within a table,
it accumulates linearly down the table: `med_dy ≈ residual × (rows above the median run)`. That is why the
class is a table class, why `med_dy` scales with row count, why `med_dx` is ≈ 0 everywhere (max |med_dx| over
the 20 is 0.5 pt), and why no single constant offset explains the population — the residual's **sign and size
are set per document by how the writer's twip grid lands on the renderer's grid.** The part of this that is
engine-side and measurable on this pod is the rung: on five of the twenty the writer declares every row exactly
0.50 pt (10 tw) shorter than the page's pitch, and a Word-faithful renderer reproduces a **measured staircase of
exactly −0.50 pt per row** (§3.2). The part that is Google-side cannot be closed by a geometry change that
LibreOffice can validate, because on **13 of the 20 the emitted `.docx` is already faithful — 12 of them to
≤ 0.39 pt median with zero runs out, the 13th to +1.22 pt median and 6 runs out against a budget of 13** — while
Google reads −7.7 to +8.0 pt on the same files (§3.1).

---

## 1. The population, re-censused: 20, not 19 — and only 6 of them are on the current engine

`benchmarks/gverify/*.json`, predicate `failed == ["18_displacement"]` (the predicate
`classpick.py:704-712` uses) returns **20**, not the 19 the 28 Nov census
(`FINDINGS/18D-CENSUS-19-AND-THE-GAP-LAW-AGENT-28NOV.md`) reports. Both directions of the difference are real:

* `10_stamp_as_image` has left the set — it now fails `18_displacement` **and** `59_shape_anchor`;
* `16_right_aligned_amounts_txtpos` and `22_invoice_four_columns_txtpos` have **entered** it on the current
  engine (both were 42/42 after an earlier fix — see the `DocxWriter.java:6977-6986` comment: *"raising
  `w:before` to the row's own height … took BOTH documents from 41/42 to 42/42"*). **The landed form of that
  rule does not reproduce the hand-edited probe that justified it**, which is a regression worth a slot of its
  own.

**Only 6 of the 20 carry HEAD's engine fingerprint** (`f4ce54f257d15f1c`, measured 2026-11-29 01:15–01:16);
the other 14 carry `a05b20eb05fe0fc8` from 27–28 Nov. `gverify.py:stale_by_check()` would flag all 14, and
`benchmarks/RANKING.csv` is stamped on a third engine again. **Any count of this class taken off the store is
a count of a mixed-engine population.**

### The "47" is not a document count

`classpick.py --leverage` prints `18_displacement  48.0`, and that number is **not** 48 documents. Its
definition (`classpick.py:214-263`) is `Σ 1/|failed|` over documents: a solo document contributes 1.0, a
document failing five checks contributes 0.2. So 48.0 = 20 solo + 89 documents sharing the failure. The
"realistic yield 1–6, not 47" claim is therefore **right in its conclusion and wrong in its comparison**: the
47/48 was never a count of documents that would go clean, and `classpick.py` says so in the line it prints
above the table — *"what each check is WORTH, not permission to take one."*

---

## 2. The mechanism, named, with the code that produces it

### 2.1 The row's height is declared on the writer's grid, not the renderer's

| what | where |
|:--|:--|
| the row's declared height, from the page's own row edges | `DocxWriter.java:6571` `int rowHeightTw = Math.max(rowTwHere, rowLineTw);` |
| the deliberate 10 tw (0.50 pt) under-declaration of every pitch-bound row | `DocxWriter.java:6601` `if (pitchBinds && footRoom && rowHeightTw > ROW_RUNG_UNDER_TW) rowHeightTw -= ROW_RUNG_UNDER_TW;` |
| the constant | `DocxWriter.java:54` `ROW_RUNG_UNDER_TW = 10` |
| the guard that decides whether a row may give up the rung | `DocxWriter.java:56` `FOOT_ROOM_MIN_TW = 100`, computed `:6593-6600` |
| the emit | `DocxWriter.java:6687-6688` `<w:trHeight w:val="rowHeightTw" w:hRule="atLeast"/>` |
| the cell's baseline inside the row | `DocxWriter.java:7010-7020` `cellBeforeTw = round(LINE_BASE * (rowHeightTw - cellBoxTw))`, `LINE_BASE = 0.8f` at `:220` |
| the table's top edge, from the first baseline | `PdfToWord.java:9495-9502` `t.rowTopPt = rowEdge[0] - 0.8f * lastPitch` |

### 2.2 Why it is exact in one renderer and not in another

The writer's two halves are a **pair that cancels only when `laidRowHeight == declaredRowHeight`**:

```
tableTop        = rowEdge[0] - 0.8 * pitch                 (PdfToWord.java:9502)
baseline(row n) = tableTop + Σ_{i<n} laidRow_i + 0.8 * rowHeight_n     (DocxWriter.java:7010-7020)
```

With `laidRow == declaredRow == pitch` this collapses to `baseline(n) = rowEdge[0] + n*pitch`, which is the
page's own baseline. Any per-row difference `δ = laidRow - pitch` is charged **once per row** and never
corrected, so the displacement at row *n* is `n·δ` and the document's `med_dy` is `δ × (rows above the median
run)`. Two sources of `δ`:

* **engine-side (measurable here):** `ROW_RUNG_UNDER_TW` declares `pitch − 0.50 pt`. A renderer that honours
  `w:trHeight` 1:1 then lays `pitch − 0.50`, giving `δ = −0.50 pt/row`. Measured below, exactly.
* **renderer-side (Google):** Google lays a row *not* at its declaration. The repo's own four-point ladder
  (**PRIOR**, `DocxWriter.java:6555-6560`, four declarations, one document, exported through Drive 27 Nov)
  measured laid = 19.15 / 18.40 / 18.15 / 19.90 pt for declared 18.00 / 17.50 / 17.00 / 19.00 pt — i.e. Google
  lays **≈ +0.90 to +1.15 pt above the declaration**, and responds to a −0.50 pt declaration change with a
  −0.75 pt change in the laid row. That is `δ = +0.75…+1.15 pt/row` where the writer declares the pitch.

**So the class is one mechanism with two signs**, which is exactly what the store shows: **11 of the 20 have
positive `med_dy`** (the laid row is taller than the pitch — the rung did not fire, or fired too weakly) and
**9 have negative** (the rung fired and over-corrected, or the row is structurally short).

### 2.3 Why the failure is a count and not a median

`verify_google.py:6077-6103` fails a page when `n_out > max(2, ceil(0.05·n))` where
`n_out = #{|dy| > clamp(0.35·size, 1.5, 4.5)}`, or when every run is out, or when one run exceeds twice its own
tolerance. **`med_dy` is reported and never scored** (`verify_google.py:6122-6128`). On a 20-run document the
budget is 3, so **four runs beyond ~2.5–3.0 pt fail the document while its median can read 0.7 pt.** That is
why every steering number in the store looks small and every document still fails: the class lives in the tail,
and the tail is `δ × n` crossing the tolerance somewhere down the page.

---

## 3. Measurement evidence

### 3.1 The full 20, measured this session

Each row: the check's reported Google offset (**GOOGLE (store)**), then the *same check code*
(`tools/p2w-bench/verify_google.py`, run unmodified via a scratch copy) applied to the **same `.docx`** rendered
by LibreOffice (`soffice --headless --convert-to pdf`), then the emitted row geometry read straight out of
`word/document.xml`, then the modal staircase step of the per-run `dy` in the LO render.

| document | Google med_dy / worst | LO med / worst | LO runs out (budget) | rows | declared trHeight | source pitch | modal dy step |
|:--|--:|--:|--:|--:|--:|--:|--:|
| 16_right_aligned_amounts_txtpos | −2.8 / 4.6 | **0.01 / 0.01** | 0 (4) | 13 | 19.00 | 19.00 | 0.00 |
| 22_invoice_four_columns_txtpos | −3.6 / 6.3 | **0.01 / 0.51** | 0 (4) | 16 | 18.75 | 19.00 | +0.50 |
| 303_discharge_summary | +0.9 / 3.1 | **0.33 / 1.00** | 0 (3) | 5 | 15.00 | 15.00 | +0.10 |
| 306_clinical_protocol_synopsis | −0.4 / 6.6 | −4.26 / 4.71 | **61 (4)** | 20 | 16.50 / 14.00 | 17.00 / 14.00 | **−0.50** |
| 30_mixed_font_sizes_one_baseline_txtpos | +2.3 / 4.2 | **0.01 / 0.71** | 0 (2) | 6 | 18.00 | 18.00 | +0.60 |
| 320_balance_sheet_statutory | +7.2 / 16.2 | **0.35 / 0.75** | 0 (4) | 21 | 13.76 | 14.00 | +0.10 |
| 341_shipping_manifest | +2.4 / 21.4 | **0.39 / 0.41** | 0 (16) | 25 | 13.00 | 13.00 | +0.40 |
| 35_four_typefaces_one_page | −2.8 / 3.3 | **0.01 / 0.71** | 0 (3) | 7 | 19.00 | 19.00 | +0.70 |
| 403_crossword_puzzle | −7.7 / 10.6 | **0.00 / 2.40** | 0 (2) | 7 | 11.43 | 22.00 | +2.40 |
| 70_magazine_drop_cap_photo_caption | +2.9 / 3.1 | **0.11 / 0.61** | 0 (2) | 0 | — | 13.40 | +0.60 |
| 71_invoice_space_aligned_no_rules | +2.9 / 26.3 | +1.51 / 23.61 | **29 (4)** | 14 | 17.43 | 18.00 | +16.00 |
| 72_bank_statement_no_rules_right_amounts | −1.0 / 3.5 | **0.01 / 0.81** | 0 (4) | 18 | 17.06 | 17.00 | +0.80 |
| 74_balance_sheet_indented_subitems | +1.5 / 4.6 | **0.01 / 0.01** | 0 (3) | 10 | 17.00 | 17.00 | 0.00 |
| balance-sheet-two-columns-of-figures | −0.5 / 4.0 | 0.00 / 3.55 | **6 (5)** | 16 | 11.93 | 11.60 | **−0.40** |
| bus-timetable-station-left-times-right | +4.2 / 5.9 | **−0.01 / 0.49** | 0 (9) | 33 | 16.40 | 16.40 | +0.50 |
| eway-bill | −2.7 / 4.7 | −4.01 / 7.07 | **84 (7)** | 24 | 17.50 / 18.50 | 18.40 | **−0.50** |
| price-list-2col-dense-right-aligned | +5.8 / 8.8 | **+1.22 / 2.28** | 6 (13) | 41 | 16.29 | 16.40 | −2.30 |
| table-inside-two-column-page | +8.0 / 69.2 | −7.65 / 87.47 | **46 (4)** | 7 | 67.95 | 11.80 | +17.90 |
| table-with-no-header-row | +0.7 / 4.0 | −5.01 / 101.51 | **156 (11)** | 26 | 17.88 | 18.40 | **−0.50** |
| two-tables-stacked-with-no-gap | −1.2 / 2.9 | −2.51 / 5.51 | **34 (4)** | 13 | 18.04 | 18.40 | **−0.50** |

**The two facts that decide the whole question:**

1. **13 of the 20 are faithful in the emitted `.docx`**: LibreOffice, running the *same check*, reads median
   |dy| ≤ 0.39 pt with **zero runs out** on 12 of them, and +1.22 pt / 6 runs out (budget 13, so a pass) on
   `price-list-2col-dense-right-aligned` — against a Google reading of −7.7 to +8.0 pt on the same files. For those
   13 the displacement does not exist in the writer's output; it is created by the renderer.
2. **7 of the 20 fail locally too, and 5 of those carry a measured staircase of exactly −0.50 pt per row**
   (−0.40 on `balance-sheet-two-columns-of-figures`). −0.50 pt = 10 tw = `ROW_RUNG_UNDER_TW`, to the twip.

### 3.2 The five documents inspected in detail

**`306_clinical_protocol_synopsis` — the cleanest instance of the engine-side half.**
Source: 17.00 pt row pitch, 10 gaps, table 0 = 11 rows. Emitted: `w:trHeight w:val="330"` = **16.50 pt** — 10 tw
under the page's 340 tw — with the cell paragraph
`<w:spacing w:before="217" w:after="0" w:line="10" w:lineRule="exact"/>`, i.e. a baseline at
`217 + 0.8×10 = 225 tw = 11.25 pt` below the row's top edge and a 0.50 pt row. The renderer honours the
declaration, so every row after the first starts 0.50 pt higher than the page puts it. Measured per-run `dy`, in
page order (LO render vs source PDF):

```
Sponsor              +0.34     <- first row of table 0
Title                -0.16
Phase                -0.66
Indication           -1.16
Primary objective    -1.66
Secondary objectives -2.16
Study design         -2.66
Sample size          -3.16
Duration             -3.66
Inclusion criteria   -4.16
Exclusion criteria   -4.66     <- 10 rows, exactly -0.50 each
SCHEDULE OF …        -4.71     (table 1, declared 14.00 == pitch 14.00: no further step)
Visit/Week/…         -4.26     (constant across table 1)
```

61 of 75 runs are out at tolerance 2.6–2.8 pt. **Google's reading for this document is med_dy −0.4, worst 6.6** —
i.e. Google does *not* show the −0.50/row staircase that the bytes and LibreOffice both show. That single fact
(§6.4) is the most important refutation in this file.

**`eway-bill`** — source pitch 18.40 pt; emitted `w:trHeight` alternates **17.50 / 18.50** (11 and 7 rows), mean
18.00, i.e. −0.40 pt/row, and 12 of 21 measured steps are exactly −0.50 with the rest absorbing the alternation.
LO: med −4.01, 84 of 129 runs out.

**`table-with-no-header-row`** — source pitch 18.40; emitted 17.50 ×16 and 18.50 ×10; **20 of 49 measured steps
are exactly −0.50**. LO: 156 of 215 runs out, worst 101.51 pt.

**`two-tables-stacked-with-no-gap`** — source 18.40; emitted 17.50 ×7, 18.50 ×5, 19.50 ×1; **8 of 15 steps are
−0.50**. LO: 34 of 72 out.

**`320_balance_sheet_statutory` — the cleanest instance of the Google-side half, and the one that refutes any
"engine offset" story for it.** Source pitch 14.00 pt (15 gaps). Emitted `w:trHeight w:val="280"` = **14.00 pt
exactly** — no rung, no deficit, the page's own pitch to the twip. The first cell's XML is

```xml
<w:trPr><w:trHeight w:val="280" w:hRule="atLeast"/><w:cantSplit/></w:trPr>
<w:pPr><w:pStyle w:val="TableText"/><w:snapToGrid w:val="0"/>
       <w:spacing w:before="187" w:line="10" w:lineRule="exact"/><w:ind w:left="60"/></w:pPr>
```

so the baseline sits at `187 + 0.8×10 = 195 tw = 9.75 pt` below the row's top edge, and 187 is the page's own
measured offset clamped by `capTw = min(rowHeightTw, contentTwHere) − boxTw` in the absolute-placement branch at
`DocxWriter.java:6899-6930` (`cellPlaced`). LibreOffice lays the result at **med +0.35, worst +0.75, 0 of 73
runs out** — faithful. Google reads **med +7.2, worst +16.2** on the same bytes. There is nothing in the emitted
geometry to fix: the row is declared 14.00 pt, the page's rows are 14.00 pt apart, and the baseline is placed
from the page's own measurement. Any change to `w:trHeight` here moves a row that is already the right height.

---

## 4. The proposed patch

**Rule: no vertical advance may be carried by a construct whose laid height the writer does not control, and
the declared row height must be the page's own pitch, corrected cumulatively rather than per row.**

Concretely, in `DocxWriter.java`, in the table row loop (`:6571`–`:6690`):

1. **Delete the fixed rung** (`:6601`) and the constant (`:54`). `ROW_RUNG_UNDER_TW` is a per-row constant
   guessed from one four-point ladder on one document; §3.2 shows it landing as a literal −0.50 pt/row staircase
   in any renderer that honours `w:trHeight`, and Google's response to it is not stable across documents (§6.4).
2. **Keep a cumulative residual instead**, on the writer's grid, exactly as
   `FINDINGS/18_displacement-GOOGLE-LAYS-A-ROW-ON-WHOLE-PIXELS-0052-fixer.md` (**PRIOR**) specifies:

   ```
   laidCumTw  += pitchTw_n;                        // the page's own row height, uncorrected
   wantCumTw   = GOOGLE_ROW_GRID_TW * round(laidCumTw / (double) GOOGLE_ROW_GRID_TW);
   declaredTw  = wantCumTw - doneCumTw;            // what this row is declared at
   doneCumTw  += declaredTw;
   ```

   with `GOOGLE_ROW_GRID_TW = 15` (1 CSS px = 0.75 pt = 15 tw). This bounds the accumulated error at half a pixel
   **however many rows the table has**, instead of `n × constant`.
3. **Charge the flow what the renderer lays, not what is declared.** `writtenRowsTw` (`:6602-6604`) must add
   `pitchTw_n` (the page's pitch) while the row *declares* `declaredTw`. Without this the flow after the table
   inherits the snap and every paragraph below the table moves by the table's total residual.
4. **Where the two grids cannot agree, spend the difference in `w:before`**, not in `w:line` and not in
   `w:trHeight`: `DocxWriter.java:7010` already writes the baseline as `w:before = LINE_BASE·(rowHeightTw −
   cellBoxTw)`; the residual `declaredTw − pitchTw` should be added to that `w:before` so the baseline lands on
   the page's own baseline inside a row whose *height* is on the renderer's grid. `w:before` is the one
   construct the repo has measured at 1:1 in Google (`FINDINGS/18_displacement-WBEFORE-IS-1TO1-GOOGLE-1005-agentA`);
   `w:line` is drawn at 21.6 % (`SPACER_SPEND_FRAC`'s comment, `DocxWriter.java:57`).

The whole change is confined to the row loop and its one constant. Nothing in `PdfToWord.java` changes — in
particular `t.rowTopPt = rowEdge[0] - 0.8f * lastPitch` (`:9502`) should **not** be touched: with
`declaredRow == pitch` the 0.8 factors cancel exactly (§2.2) and `320_balance_sheet_statutory` measures 0.35 pt
because of it. `FINDINGS/18-displacement-ROWTOP-IS-ONE-PITCH-28NOV-relay.md` proposes changing it to `1.0 * lastPitch`;
that change shifts the table origin by `0.2 × pitch` (3.3 pt on `bus-timetable`) *on top of* a correct model, and
it was never measured on the corpus.

---

## 5. The honest yield

**1–3 documents, of which 1 is confirmed clean on every other applicable check. It is not 47, and it is not 20.**

| population | count | what this patch plausibly does |
|:--|--:|:--|
| solo documents in the store | 20 | — |
| … on HEAD's engine (the rest are stale rows) | **6** | the only ones a change can be judged against |
| … locally faithful already (LO: ≤0.39 pt, 0 runs out on 12 of them) | **13** | a writer-side patch cannot move these; the displacement is not in the bytes |
| … carrying the measured −0.50/row staircase | **5** | these are the patch's population |
| … with a Google measurement of this patch family | **1** | `303_discharge_summary`: **46/47 → 47/47**, worst_dy 4.1 → 3.0, from declaring its 5 rows 0.75 pt shorter per row (**PRIOR**, `FINDINGS/18-displacement-ROW-RUNG-IS-A-TRADE-27NOV-fixer.md`) |

`303_discharge_summary` fails `18_displacement` **and nothing else**, so it is the one document this patch is
known to make **clean on every applicable check**. On the other four staircase documents the patch changes the
sign and size of `δ` by 0.25 pt/row; on `table-with-no-header-row` (26 rows) that is a 6.5 pt change in the
accumulated error, which is enough to move a median but is **not** measured and could as easily overshoot. The
same patch family, measured on the full corpus in Google on 27 Nov (**PRIOR**), cost **two documents worse**
(`mobile-bill` worst_dy 9.2 → 65.9; `electricity-bill` 28.5 → 47.8) for its one gain — which is why the charter's
third non-negotiable refused it then and would refuse it again unless the guard in step 4 is right.

**The strategic conclusion is the one that matters more than the number: 13 of the 20 cannot be fixed by any
change to the emitted geometry, because the emitted geometry is already right.** The class's remaining yield is
gated on a Google round trip per candidate, not on the writer.

---

## 6. What I measured that refutes this patch (and two claims in the brief)

**6.1 No row-height model predicts the store's `med_dy`.** Five arithmetic models of how a renderer could lay
the emitted rows — (M1) at the declaration, (M2) at the cell's content height, (M3) truncated to whole pixels,
(M4) rounded up to whole pixels, (M5) content truncated to whole pixels — were computed per document from
`word/document.xml` and correlated with the stored Google `med_dy` over the 20:

```
M1  (declaration)          r = n/a  (constant 0)
M2  (cell content)         r = -0.476     predicted -10 to -127 pt where the store reads +-8
M3  (truncate to px)       r = -0.353
M4  (round up to px)       r = -0.158
M5  (content, truncated)   r = -0.476
```

**Nothing predicts it, and the two most physical models (M2/M5) predict drifts 10–20× larger than observed with
the wrong sign.** So the "Google lays the row at the cell's content height" story, which
`DocxWriter.java:6977-6986` is built on, does not describe this population.

**6.2 No emitted feature correlates with it either.** Over the 20: `rows` r = +0.26, `mean_trHeight` r = +0.37,
`row deficit` r = −0.48, `empty paragraphs` r = −0.08, `Σ w:before` r = +0.29, `source span` r = +0.04,
`source pitch` r = −0.69 (the strongest, and it is a proxy for type size, not for the mechanism). **The Google
displacement of this population is not a function of the vertical geometry the writer emitted.**

**6.3 `med_dy` is the wrong steering number.** The check fails on `n_out`, not on the median
(`verify_google.py:6085-6103`). `303_discharge_summary` fails with `med_dy` **+0.9** and `worst_dy` **3.1** on 45
runs against a budget of 3, so it needs four runs out: the only runs that can be out are the ones at
|dy| between 2.98 pt (its tolerance for 8.5 pt type) and `worst_dy` 3.1 pt — a margin of about **0.1 pt**. Any proposal justified by "it moves the median" is measuring something the check does not score.

**6.4 The rung's Google effect does not reproduce on this population, and this is the strongest refutation.**
The rung exists because Google was measured to respond to a −0.50 pt declaration change with a −0.75 pt change
in the laid row. If that held, `306_clinical_protocol_synopsis` — 10 rows at 16.50 pt declared against a 17.00 pt
pitch — would read ≈ −7.5 pt in Google. **The store reads −0.4.** LibreOffice reads −4.26, exactly the −0.50/row
staircase. So on this document **Google is *more* faithful to the page than LibreOffice is, and the rung is a
pure loss**: it costs 0.50 pt/row in every 1:1 renderer and buys nothing measurable in Google. Whether that is
because Google ignores `w:trHeight` here, or because its response is not the constant the ladder implies, cannot
be decided without a Google render (§7) — but the claim "the rung is worth −0.75 pt/row in Google" is **not
supported by the 20 solo documents**.

**6.5 Two of the brief's premises are off.** (i) It is **20**, not 19, and only **6** of them are measured on the
current engine (§1). (ii) `med_dx` is a non-issue: across the 20, |med_dx| ≤ 0.5 pt and `bad_pages` is `[0]` on
every one — the class is purely vertical.

---

## 7. What could not be measured, and what it would take

**No Google render was obtained this session, so every Google number in §3 is the committed store's, not a fresh
measurement.** The loop is blocked at the same place three earlier runs found it:

* `GOOGLEDRIVE_UPLOAD_FILE` / `GOOGLEDRIVE_CREATE_FILE` require `file_to_upload.s3key`, and a sandbox path is
  refused by the file-resolution layer:
  `403 … The file key does not belong to this project or session. The file with s3key
  '/scratch/output/303_discharge_summary.docx' belongs to another project or session; use a file uploaded by
  this project.` (reproduced this session, first call of the run). The platform `upload` tool that stages an
  `/scratch/output` file is not in this agent's tool list.
* `GOOGLEDRIVE_UPLOAD_FROM_URL` works, but needs the `.docx` at a public HTTPS URL. `gh-to-drive.py`'s own header
  records that `api.netlify.com` is not on the egress allowlist and `*.netlify.app` is denylisted, and a gist
  refuses a binary (`failed to upload … binary file not supported`, **PRIOR**). The one route that works is a
  push to a public `probe/*` branch of `kavopdf/app` — **forbidden by this task**.

**The one measurement that would settle §6.4** is a per-run `dy` dump from a Google export of
`306_clinical_protocol_synopsis`, `320_balance_sheet_statutory`, `table-with-no-header-row` and
`303_discharge_summary` — four documents, four Drive round trips, one slot. `verify_google.py` already computes
that population in-process (`:6122`) and throws it away; a copy of the file with four lines added after `:6122`
(env-var gated, as done here — see §8) prints it. Until that exists, **§2.1's engine-side half is measured and
§2.2's renderer-side half is inference from the repo's prior ladder.**

---

## 8. Where the artefacts are

| path | what |
|:--|:--|
| `/scratch/work/geom.py` | per-row `w:trHeight` / cell-content / deficit out of `word/document.xml`, plus the source PDF's own pitch |
| `/scratch/work/rung.py` | declared `w:trHeight` vs source row pitch, all 20 |
| `/scratch/work/models.py` | the five row-height models and their correlation with the stored `med_dy` |
| `/scratch/work/featcorr.py` | emitted-feature × `med_dy` correlations (§6.2) |
| `/scratch/work/vgdump.py` | `verify_google.py` + a `VGD_TSV` per-run `dy` dump after `:6122`; the instrument for §3.2 |
| `/scratch/work/tsv/lo_*.tsv` | the per-run `(page, src_roy, render_roy, dy, size, tol, out, text)` for all 20 LO renders |
| `/scratch/work/lo20/*.pdf`, `/scratch/work/p2w/out/*.docx` | the 20 renders and the 20 `.docx` built on HEAD's engine |
| `/scratch/work/final_table.json` | the §3.1 table, machine-readable |

Nothing was deleted, no engine file was edited, nothing was committed or pushed.
