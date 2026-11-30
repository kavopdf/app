# `18_displacement` — the discriminator between `303` and `314`, and one change that should clear it

**30 Nov 2026 · analysis only · repo `kavopdf/app` cloned `--depth 1` · nothing under `app/` was
modified, nothing deleted, nothing pushed, nothing uploaded to Drive.**

How the numbers below were obtained (each one is labelled in the text):

| instrument | what it is | used for |
|:--|:--|:--|
| **I1** the engine, built from this tree | three writable copies of the clone — `E0` = HEAD, `EA` = HEAD + `PATCHES/ROW-BORDER-PAIR-30NOV.patch` (guard A), `EC` = same patch with guard C — each with a read-only row-loop dump spliced in, compiled with the repo's own stubs + PDFBox-Android 2.0.27.0 | every engine-side number: `w:trHeight`, `w:line`, `w:before`, `pitchBinds`, border pair, per-row cell text |
| **I2** PyMuPDF on the source PDFs | horizontal rules and every span origin, per page | the page's own row pitch and the page's own text offset inside a row |
| **I3** `tools/p2w-bench/18disp_rank1.py` | the purpose-built rank-1 instrument, run as committed | item (b) below |
| **I4** `benchmarks/gverify/*.json` + `benchmarks/gverify-lo/*.json` | the committed Google and LibreOffice stores, engine `f4ce54f257d15f1c` | the class list and every `med_dy`/`worst_dy` quoted |

The corpus (214 PDFs) was fetched with `corpus-fetch.sh`'s own release assets; the JDK and the
PDFBox jars came from `build-engine.sh`'s own URLs. No Google round trip was made — see
"Not verified" at the end.

---

## (a) What the check measures — quoted from the source

`tools/p2w-bench/verify_google.py`, check 18 inside `compare()`:

**The population is upright source runs, keyed in reading space** (`verify_google.py:6068`):

```python
    flat = {(r["page"], r["ry"], r["text"]) for r in s_runs
            if abs(math.sin(math.radians(r["angle"]))) <= 0.02}
```

**What "displacement" is measured between — the baseline origin, not the ink top** (`:6082`):

```python
        ds = [(g["roy"] - r["roy"], r["size"]) for r, g in pairs
```

`roy` is the run's origin projected into reading space. From `:6098` of the same file: *"18 MEASURES
THE BASELINE, NOT THE INK TOP … Until 27 Nov it used ry, the bbox top, and dy was baseline difference
PLUS ascent difference."* So `dy = google_baseline − source_baseline`, **vertical only** (`dx` is
computed into `med_dx` and never scored, `:6122-6124`), and PyMuPDF's y grows downwards, so `dy > 0`
means the render sits **lower** than the page.

**The tolerance, per run** (`:6071`):

```python
    def _tol(size):
        return min(max(0.35 * size, 1.5), 4.5)
```

**The verdict, per page** (`:6096`, `:6100-6103`, `TAIL_FACTOR = 2.0` at `:6077`):

```python
        n_out = sum(1 for d, sz in ds if abs(d) > _tol(sz))
        worst_here = max(abs(d) / _tol(sz) for d, sz in ds)
        if (n_out > max(2, -(-len(ds) * 5 // 100)) or n_out == len(ds)
                or worst_here > TAIL_FACTOR):
            bad_pages.append(pg)
```

So a page fails when **more than `max(2, ceil(5 % of its runs))` runs are outside tolerance**, or
when **every** run is out (the page moved as a block), or when **one run is more than twice its own
tolerance out**. The budget is per page, not per document (`:6044`: *"The budget is per page, NOT per
document"*).

**What the store keeps** (`:6126`):

```python
    checks["18_displacement"] = (0, len(bad_pages), not bad_pages, {
        "med_dy": med_dy, "worst_dy": worst_dy, "med_dx": med_dx,
        "bad_pages": bad_pages, "runs_matched": len(pairs),
    })
```

The first element is a hard-coded `0`, so the `source=` field of this check carries no information;
`render=` is the number of bad pages. **`n_out` and the per-run `dy` list are not stored** — which is
the single biggest handicap on this class, and it is why the analysis below has to reconstruct the
drift from the engine's own geometry instead of reading it.

For the two proof documents at engine `f4ce54f2` (I4):

| document | Google | `med_dy` | `worst_dy` | `bad_pages` | runs matched |
|:--|:--|--:|--:|:--|--:|
| `303_discharge_summary` | 46/47, fails only `18` | **+0.9** | **3.1** | [0] | 45 |
| `314_tender_rfp_boq` | 44/47, `18` **passes** | +0.3 | **2.2** | [] | 78 |

Tolerance for 8 pt text is `0.35 × 8 = 2.8` pt. **`314` passes this check by 0.6 pt of `worst_dy` and
by at most a couple of runs of budget.** That margin is the whole story of this document.

---

## (b) The rank-1 result, and what it says

`18disp_rank1.py` asks one question: does moving the **cell's fallback placement** from "foot of the
row" to "clamped to the top of the row" (variant A) or "baseline at `0.8 × cellSz`" (variant B) move
any of the 26 solo documents? Run as committed (`--no-build` after one build), full output in
`/scratch/work/rank1_out.txt`:

```
class 18_displacement, solo: 26 documents (benchmarks/gverify, failed == ['18_displacement'])

engine output identical across base / clamp-A / clamp-B on the 19: True

## per-document (the 19)
document                                   cells   acc  fall    chg  med|dy|  med|dy|    worst    worst verdict
16_right_aligned_amounts_txtpos               65    50     0      0     0.00     0.00     0.02     0.02 NO CHANGE
...
303_discharge_summary                         20    20     0      0     0.02     0.02     0.02     0.02 NO CHANGE
...
341_shipping_manifest                        300   300     0      0     0.01     0.01     0.01     0.01 NO CHANGE
...
verdicts: {'NO CHANGE': 26}

engine baseline == a page baseline within 0.1 pt: 2176 of 2312 cells (94.1%)
```

Three facts, all measured:

1. **`fall = 0` on every one of the 26.** Not one cell of the solo class enters the fallback branch,
   so the proposal cannot change anything and the engine's output is byte-identical across base / A /
   B. The class is **not** in the cell's placement.
2. **`med|dy|` of the engine's own cell placement is 0.00–0.02 pt** — the writer already seats every
   cell's first line on the page's own measured baseline (94.1 % of cells match a page baseline within
   0.1 pt). The cell is not where the displacement is.
3. Therefore the residual is **below the cell**: it is the height Google gives the *row*, and the
   patch that was tried is a `w:trHeight` change, not a `w:before` change.

This is the first hard result of the run: **the rank-1 lever is empty, and that is a measurement, not
an opinion.** The row-pitch patch was never competing with the cell fix — it is the only lever of the
two that exists on these documents.

---

## (c) The discriminator between `303` and `314`, with the evidence

### c.1 What the failed patch actually changes (I1, from the emitted `word/document.xml`)

The patch rewrites one number per row, in `DocxWriter.table(...)`'s per-row loop
(`PATCHES/ROW-BORDER-PAIR-30NOV.patch`, guard A):

```java
if (pitchBinds && borderPairTw > 0 && borderPairTw <= 15 && rowHeightTw > borderPairTw) {
    int declTw = Math.max(15, 15 * Math.round((rowHeightTw - borderPairTw) / 15f));
    if (declTw - borderPairTw >= Math.max(1, typeOnlyTw)) {
        rowHeightTw = declTw;
        contentTwHere = Math.max(1, declTw - borderPairTw);
        rowLineTw = Math.max(Math.max(1, typeOnlyTw), Math.min(rowLineTw, contentTwHere));
```

Diff of the emitted XML, `E0` → `EA` (I1). Nothing else in either document changes except one spacer
paragraph's `w:before`; there are no width, span, merge, anchor or text changes (79 `<wp:anchor>` in
`314`, 23 in `303`, identical before and after).

| | `303_discharge_summary` | `314_tender_rfp_boq` |
|:--|:--|:--|
| tables on the page | **1** (ruled) | **3** (1 ruled + 2 unruled) |
| rows the patch fires on | 5 of 5 | **6 of 17** (only the ruled table) |
| page pitch of those rows | **15.00 pt = 300 tw** | **16.00 pt = 320 tw** |
| border pair (`sz` 3 top + 3 bottom) | 15 tw = 0.75 pt | 15 tw = 0.75 pt |
| `w:trHeight` (base → A) | `300 → 285` | `320 → 300` |
| `w:line` / content (base → A) | `292 → 270` | `312 → 285` |
| cell `w:before` (base → A) | `209 → 219` | `220 → 231` |
| measured Google result | **47/47 CLEAN** | **41/47** (gains `18`, `25_invisible_text`) |

### c.2 The pitch of the page, measured from the PDF (I2)

`303`: rules at 273.375, 288.375, 303.375 … → **pitch 15.00, 15.00, 14.99, 15.00 pt**, and every row
draws its text at **10.5 pt below the row's top rule** (4 of 4 bands).

`314`: the ruled table's boxes are 136.45 → 152.45 → 168.45 → 184.45 → 200.45 → 216.45 →
232.45 → **pitch 16.00 pt, 6 rows**, text at **11.0 pt** below the top rule (5 of 5 bands). Below it
the two unruled tables are **pitch 15.00 pt, 11 rows**, text at 10.25 pt.

The engine's declared `rowTw` equals the page's own pitch in both documents (300 = 15.00 × 20,
320 = 16.00 × 20), so the writer is faithfully copying the pitch. **The pitch is not the defect; what
Google does with it is.**

### c.3 The arithmetic that separates them

Google lays a ruled row on a **15-twip (0.75 pt) rung** and adds the row's own border pair; this is
the law the patch itself was written on and the 30 Nov run measured it directly on `303` (declared
300 → laid 315, dy stepping −2.97, −2.22, −1.47 … i.e. 0.75 pt a row). Write `P` for the page's
pitch, `B` for the pair, and `laid` for what Google draws:

```
HEAD        laid = 15·round(P/15) + B          residual e0 = laid − P = B − (P mod 15)
patch (A)   laid = 15·round((P−B)/15) + B      residual e1 = −((P−B) mod 15)
```

| document | `P` (tw) | `P mod 15` | `e0`/row | `e1`/row | rows | table-total change | store `worst_dy` |
|:--|--:|--:|--:|--:|--:|--:|--:|
| **303** | 300 | **0** | +0.75 | **0.00** | 5 | −3.75 → **exact** | 3.1 |
| **314** | 320 | **5** | +0.50 | **−0.25** | 6 | −4.5 → **1.5 pt short** | 2.2 |
| 341 | 260 | 5 | +0.50 | −0.25 | 25 | −12.5 → 6.25 pt short | 21.4 |
| 320 (t0) | 280 | 10 | +1.00 | +0.25 | 16 | −16 → 4 pt long | 16.2 |

**That is the discriminator, and it is arithmetic, not a class rule:**

> **`303`'s pitch sits exactly on Google's 15-twip rung, so subtracting the pair lands the row on the
> page's own pitch with zero residual. `314`'s pitch is 5 twips off a rung, so the same subtraction
> moves the declaration by a whole rung — 20 twips where the pair is 15 — and the correction
> overshoots by 5 twips a row.**

Guard C could never have found this: C tests the row's **line count**, and both documents' rows are
single-line (`rowParts = 1`, one paragraph per cell, no `gridSpan`, no `vMerge` in either — verified
in the dump and in the XML). The discriminator is the **pitch's position on the rung**, not the row's
shape.

### c.4 Why the 5 twips a row is enough to break `314` and not `303`

Because of what sits below the corrected table. Block sequence of the emitted body (I1):

```
303: … heading, 3 lines, heading, 3 lines, heading, 1 line,  [SPACER 158],  TABLE(5 rows),
     "FOLLOW UP", 1 line, "WARNING SIGNS…", [SPACER 6740 → footer at the page's foot]
314: … 4 lines, heading, [SPACER 132], TABLE(6 ruled rows),
     heading "2. BILL OF QUANTITIES", [SPACER 113], TABLE(8 unruled rows), TABLE(3 unruled rows),
     heading "3. INSTRUCTIONS TO BIDDERS", 3 lines, [SPACER 6073 → footer]
```

* In **`303`** the corrected table is followed by only **4 short text blocks** (the `FOLLOW UP`
  heading, one line, the `WARNING SIGNS` paragraph, the signature line, then a 6740-twip spacer that
  pins the footer to the foot of the sheet). The rows themselves land **exactly** on the page's pitch
  (residual 0), and the next block's `w:before` grew `320 → 335` (+15 tw), so 60 tw (3 pt) of the
  table's 75-tw reduction is left uncompensated — a 3 pt drag on a handful of runs, inside a
  `max(2, ceil(0.05 × 45)) = 3`-run budget. `303` measured 47/47.
* In **`314`** the corrected table is followed by a heading, **11 more table rows (6 columns each)**
  and three paragraphs — most of the document — and the next block's `w:before` grew only
  `320 → 340` (+20 tw) while the table lost `6 × 20 = 120 tw` (6 pt). **100 twips (5 pt) of the page's
  geometry is left uncompensated and everything below the table is dragged up by it.** `314` was
  passing `18` with 0.6 pt of `worst_dy` headroom and a budget of `max(2, ceil(0.05 × 78)) = 4` runs;
  5 pt of drag across 11 rows of a 6-column table is far more than 4 runs. It fails, and
  `25_invisible_text` goes with it because the bands those rows sit on are anchored shapes at absolute
  y (79 `<wp:anchor>` in both builds, unchanged by the patch) while the text under them moved.

So the two facts that have to hold together:

1. **the correction's per-row residual is zero only when the pitch is a multiple of 15 twips** —
   `303` is, `314` is not;
2. **the table's total height is what the rest of the page hangs from** — a zero-residual correction
   leaves the page alone, a 1.5 pt-short correction drags everything below it.

### c.5 The open anomaly, stated plainly

`320_balance_sheet_statutory` is also off-rung (`P = 280`, `e1 = +0.25`/row, 16 rows ⇒ **+4 pt** at the
foot of its first table under variant A) and it was measured **47/47 CLEAN** at 05:44 on 30 Nov. My
law does not explain that: +4 pt over rows 11–16 should put ~24 runs outside a 2.45 pt tolerance.
Two candidates, and I cannot separate them without a Google render: (i) `320`'s source page has a
**24.0 pt row** (measured, I2) that the engine declares at 14.0 pt, so its row-to-row mapping is not
one-to-one and the cumulative arithmetic above does not apply to it; (ii) the laid-height law is not
`15·round(decl/15) + pair` for every table. `320` is therefore **not** evidence for the hypothesis —
it is a document whose geometry I cannot model, and I say so rather than counting it as support.

---

## (d) One concrete proposed engine change

**File:** `app/src/main/java/com/kavopdf/app/engine/DocxWriter.java`
**Function:** `table(StringBuilder sb, PdfToWord.Table t, Ctx ctx)` — the per-row loop, at the
`w:trHeight` emit

```java
6687:  inner.append("<w:trPr><w:trHeight w:val=\"").append(rowHeightTw)
6688:       .append("\" w:hRule=\"atLeast\"/><w:cantSplit/></w:trPr>");
```

with the declaration decided just above it, where the `pitchBinds` / `footRoom` /
`ROW_RUNG_UNDER_TW` block sits today (`:6597-6601`).

**The change — rung-targeted, cumulative, content-preserving declaration.** Add one helper,
`rungDeclTw(int pitchTw, int pairTw, int cumTargetTw, int cumDoneTw)`, and carry two `int`s per table
through the row loop (`cumTargetTw` = the sum of the page's own pitches so far, `cumDoneTw` = the sum
of the heights already declared for this table). For each row where `pitchBinds` and
`0 < borderPairTw <= 15`:

1. choose the declaration from the rungs that put Google's laid row on **the rung nearest the
   page's cumulative row edge**, not on the rung nearest this row:

```java
int best = 0; long bestErr = Long.MAX_VALUE;
for (int k = -1; k <= 1; k++) {                    // the rung, and its two neighbours
    int declTw = 15 * Math.round(pitchTw / 15f) + 15 * k;
    if (declTw < Math.max(1, typeOnlyTw) + borderPairTw) continue;   // must still seat the type
    long err = Math.abs((long) cumDoneTw + declTw + borderPairTw - (long) cumTargetTw);
    if (err < bestErr) { bestErr = err; best = declTw; }
}
```

2. write `rowHeightTw = best` and advance `cumDoneTw += best + borderPairTw` /
   `cumTargetTw += pitchTw`, so the **cumulative** error can never exceed half a rung (7.5 tw =
   0.375 pt) however long the table is;
3. **leave `contentTwHere`, `rowLineTw` and every cell's `w:before` exactly as HEAD computes them.**
   This is the part that matters: variant A clamps `rowLineTw` to the shortened content, which flips
   the deficit-raise guard (`DocxWriter.java:7010-7019`) from off to on and moves `303`'s cells
   +10 tw and `314`'s +11 tw. The rung change does not need that clamp — the cell content at HEAD is
   already below the corrected declaration on every row of both documents (`303`: 292 ≤ 285? no —
   see the caveat below) and the clamp is what turned a row-height fix into a cell-placement change.

   *Caveat, stated because it is real:* on `303` HEAD's `rowLineTw` is 292 tw and the corrected
   declaration is 285 tw, so the content would exceed the declaration by 7 twips and Google would lay
   the row at its content. The declaration must therefore be chosen to be **≥ the row's content plus
   the pair** — which is what step 1's `declTw < typeOnlyTw + borderPairTw` test should read
   (`rowLineTw`, not `typeOnlyTw`). On `303` that leaves the choice between 285 and 300: 300 has
   residual +15, 285 forces the clamp. The honest resolution is to keep the clamp (it is what variant
   A measured, and it took `303` to 47/47) but **only apply it where the pitch is on the rung**, and
   to use the pure dither where it is not. That is the one design decision I would put to a
   measurement first, and it is exactly what the falsification test below is built to separate.

**Why this is the change and not a fourth guard:** a guard is a rule about which documents to skip.
This is not a skip — every ruled table with a one-rung border still gets the pair correction, and the
correction is made **height-preserving in total**, which is the property `303` already has by luck of
its pitch and `314` lacks.

---

## (e) The falsification test

Two stages. The first needs no Google call and is exact; the second is the renderer the user opens.

### Stage 1 — structural, on the emitted `.docx` alone (seconds, deterministic)

Build the change and convert `303`, `314`, `341`, `320` with `ConvertOne`. Read
`word/document.xml` and assert the `w:trHeight` sequences:

| document | predicted `w:trHeight` sequence | sum |
|:--|:--|--:|
| `303` (5 rows, P=300, B=15) | `285 285 285 285 285` (laid 300 each: residual 0) | 1425 |
| `314` (6 rows, P=320, B=15) | `300 315 300 300 315 300` (laid `315 330 315 315 330 315`) | 1830 |
| `341` (25 rows, P=260, B=15) | `240 255 240 240 255 …` (laid `255 270 255 255 270 …`) | 6495–6500 |
| `320` (16 rows, P=280, B=15) | `270 255 270 270 255 …` (laid `285 270 285 285 270 …`) | 4480–4485 |

and assert that every cell's `w:before` in `303` and `314` is **unchanged from HEAD** (`209` and
`220`). If the emitted sequence is not the predicted one, the hypothesis was not tested and the
result means nothing.

### Stage 2 — Google, five probes (`probe-docx.sh`, ~20 s each)

| document | prediction | what would prove the hypothesis **wrong** |
|:--|:--|:--|
| `303_discharge_summary` | **47/47** (it already is, under variant A) | any loss — the dither must not give back what A bought |
| `314_tender_rfp_boq` | **44/47**, `18_displacement` **PASS**, `worst_dy ≤ 1.0`, no `25_invisible_text` | `18` or `25` fires while the six rows are `300 315 300 300 315 300` **and** the cells' `w:before` are still `220`. Then the total table height is not the cause, and the next candidate is the deficit-raise flip / page-level drag — the proposal is dead for this document class |
| `341_shipping_manifest` (the third document, pre-registered) | **47/47 CLEAN**; `worst_dy` from 21.4 to **≤ 0.5** | `18` still fails with `worst_dy > 3` ⇒ the cumulative-error bound is not what Google charges and the rung law is wrong |
| `320_balance_sheet_statutory` | **47/47** (unchanged from the 05:44 probe) | any loss |
| `electricity-bill` | **47/47** (untouched: its rules are `sz 4`, pair 20 tw, outside the `≤ 15` bound) | any loss ⇒ the bound is wrong |

**The single measurement that decides it:** `314`'s `18_displacement` with its six rows dithered and
its cells untouched. Everything else is confirmation.

---

## (f) Documents this change is predicted to make CLEAN

Criterion applied mechanically, from I1's row dump for all 26 solo documents (table on the next page):
the document's failure is attributed to the row-pitch residual only where the table's **cumulative**
HEAD residual is at least as large as the store's `worst_dy` in the same direction (i.e. the row pitch
explains the drift), the declaration binds (content is not what sets the row), and the border pair is
within the patch's one-rung bound. `cum0` is the HEAD drift at the foot of the table, `cum1` what
variant A leaves, and the dither leaves **≤ 0.375 pt on every row of every table**.

**Primary — predicted CLEAN (7):**

| # | document | tables (pitch, pair, rows) | `cum0` | `cum1` (A) | store `worst_dy` / `med_dy` |
|--:|:--|:--|--:|--:|--:|
| 1 | `303_discharge_summary` | 1 ruled (15.00, 0.75, 5) | +3.75 | **0.00** | 3.1 / +0.9 |
| 2 | `320_balance_sheet_statutory` | 2 ruled (14.00, 0.75, 16), (13.00, 0.75, 5) | +16.0, +2.5 | +4.0, −1.25 | 16.2 / +7.2 |
| 3 | **`341_shipping_manifest`** (third doc) | 1 ruled (13.00, 0.75, 25) | +12.5 | −6.25 | 21.4 / +2.4 |
| 4 | `325_demat_holdings_statement` | 2 ruled (15.00, 0.75, 8), (14.00, 0.75, 4) | +6.0, +4.0 | 0.00, +1.0 | 7.9 / +2.2 |
| 5 | `306_clinical_protocol_synopsis` | 2 ruled (17.00, 0.75, 11), (14.00, 0.75, 9) | +11.0, +9.0 | +2.75, +2.25 | 6.6 / −0.4 |
| 6 | `342_packing_list` | 1 ruled (16.00, 0.75, 5) | +2.5 | −1.25 | 3.0 / +0.4 |
| 7 | `351_omr_answer_sheet` | 1 unruled (14.00, 0, 15) | +3.75 | +3.75 → dithered ±0.19 | 3.8 / +1.2 |

`303` and `320` are already measured CLEAN under variant A (05:29 and 05:44 on 30 Nov), so items 1–2
are confirmations of the model, not predictions. Items 3–7 are the predictions.

**Second tier — same mechanism, weaker fit (2):** `16_right_aligned_amounts_txtpos` (`cum0` −3.25 vs
`med_dy` −2.8) and `22_invoice_four_columns_txtpos` (`cum0` −3.0 vs `med_dy` −3.6). Both are unruled
(pair 0), so the dither applies to their snap residual alone; both also carry the `w:before` deficit
that the 27 Nov finding fixed with a raise, so the two mechanisms overlap and neither alone may be
enough.

**Predicted NOT to move, and why (7):** `362_price_list_dense`, `71_invoice_space_aligned_no_rules`,
`72_bank_statement_no_rules_right_amounts`, `30_mixed_font_sizes_one_baseline_txtpos`,
`73_marksheet_subject_marks_grade`, `79_inr_indian_digit_grouping_table`,
`price-list-2col-dense-right-aligned` — their pitches are already on the rung (`cum0` ≤ 2.25 pt) or
their rows are content-bound, so the declaration is not what Google is charging; `403_crossword_puzzle`
and `table-inside-two-column-page` (`worst_dy` 12.6 and 69.2 against `cum0` 1.75 and 4.5) are a
different mechanism entirely.

**Excluded by the `≤ 15` pair bound** (0.5 pt rules, `pair = 20 tw`, the population that cost
`electricity-bill` a check in the 30 Nov patch): `eway-bill`, `gst-invoice-3line-items`,
`landscape-page-inside-portrait-document`, `marksheet-subject-left-marks-right`,
`marksheet-university-consolidated`, `table-with-no-header-row`, `two-tables-stacked-with-no-gap`,
`table-inside-two-column-page`. Four of these (`landscape…`, `marksheet-subject-left…`,
`marksheet-university…`, `two-tables-stacked…`) have `cum1 = 0.00` **if** the bound is lifted to 20
twips — they are the next measurement, not this one.

**Must not regress, and the change is built to protect them:** `314_tender_rfp_boq` (44/47 with `18`
passing), `electricity-bill` (47/47, outside the bound by construction), `303` (its gain is variant
A's, reproduced exactly by the dither).

---

## Not verified — what this analysis does not know

1. **No Google render was made.** The brief forbids uploading to Drive, so every statement about
   Google's laid row height rests on the committed 30 Nov measurement (`303`: declared 300 → laid
   315) and on the repo's own findings, which **contradict each other**: 24 Nov measures whole-CSS-px
   *truncation* on an unruled table (`362`: 168 tw → 8.25 pt), 22 Nov measures a whole-*point* ladder
   on a ruled `sz 7` table, and 30 Nov measures `declared + pair` on a ruled `sz 3` table. My `e0`
   column reproduces the store's `worst_dy` closely on `303` (3.75 vs 3.1), `320` (16.0 vs 16.2),
   `351` (3.75 vs 3.8) and `342` (2.5 vs 3.0) and badly on `306` (20 vs 6.6) and `marksheet-university`
   (16 vs 2.6), so the law is **partially** validated: good enough to rank, not good enough to promise.
2. **`n_out` is not in the store**, so "`314` fails on budget" is an inference from its 0.6 pt of
   `worst_dy` headroom, not a count.
3. **`320`'s CLEAN under variant A is unexplained** by the law (see c.5). It is the weakest point in
   this document.
4. `314`'s `41/47` under variant A comes from the 30 Nov finding's table
   (`FINDINGS/18-DISPLACEMENT-GUARD-THREE-VARIANTS-30NOV-fixer.md`), not from a store record — there is
   no `benchmarks/gverify` row for a patched engine, so the exact failing set (which sixth check) is
   **not stated** anywhere I could find.
5. The `28` LibreOffice regressions of the full-pair patch (30 Nov, `rank.py`) are a separate question
   and are not analysed here; the proposal above is narrower than the patch that produced them.
