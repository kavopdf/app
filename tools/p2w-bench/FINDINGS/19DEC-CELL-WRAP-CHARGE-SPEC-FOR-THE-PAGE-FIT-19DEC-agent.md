# SPECIFICATION — a cell-WRAP charge for `tools/p2w-bench/page-fit.py`

Read-only survey of `kavopdf/app` @ `--depth 1`. Nothing committed, nothing pushed, no code written
into the repository. Engine in the tree: `76ea28c21e01ef34`.

---

## 0. The one-line answer

Charge a table row as the renderer lays it — `max(laid(d), tallest cell content)` — and charge each
cell paragraph's line at **Google's own line box for the line's face**, not at the flat 1.2 em the
model uses today:

| face | em of the run's size | where it is measured |
|---|--:|---|
| Noto Sans / Noto Serif (Latin) | **1.18** | `DocxWriter.java:212` `GOOGLE_LINE_EM`, measured on 41_coloured_headings |
| Noto Serif / Sans Devanagari | **1.555** | measured in Google Docs, 17 Dec: 20 pt lays 31.10 pt |
| Noto Naskh Arabic | **1.73** | measured in Google Docs, 12 Dec (`DocxWriter.java:3051`) |
| Noto Serif Tamil | **1.5586** | LibreOffice-measured only (`DocxWriter.java:985`) |
| Noto Nastaliq Urdu | **2.10 — NOT MEASURED IN GOOGLE** | the 19 Dec finding's 2.1 em is the pitch the *source page drew* |

Line count = `ceil(text advance / (tcW − w:ind))`, advance = `0.5 em × chars` (the engine's own
proxy, `DocxWriter.java:8881`).

**On section 06 this predicts 17 083 tw against the 15 850 tw budget — over by 1 233 tw (61.7 pt).**

---

## 1. What the model is today

`tools/p2w-bench/page-fit.py`

- `para_tw` (84-104): one line box per paragraph, `before + round(1.2 × size × line/240 × 20)`,
  with the 2.25 pt clamp at 102-104.
- `cell_content` (107-108): `sum(para_tw(p) for p in tc/p)` — one line per paragraph, always.
- `elem_tw` (193-199): **a table is charged `Σ laid(trHeight)` and nothing else.** The cell content
  is never read for height, only for slack in `shave_table` (202-227, line 212).

So there are two independent holes: a row is charged its *declaration* even when its content is
taller, and a line is charged 1.2 em when Google lays the face's own box.

## 2. What the engine knows, and what it emits

| what | where |
|---|---|
| row lattice `laidTw(d) = (round(d/15)+1)*15` | `DocxWriter.java:96-111` |
| `GOOGLE_LINE_EM = 1.18f` | `DocxWriter.java:203-212` |
| Google's line advance law: `w:before + max((w:line/240)×lineHeight(face,size), 0.069×size)` | `DocxWriter.java:217-227` |
| measured face table (LO side) `loFaceEm` 1.3036 / 1.5586 / 1.3636 | `DocxWriter.java:981-992` |
| `wrapsAt`: lines = `ceil(len / floor(availTw / (0.5 × size × 20)))` | `DocxWriter.java:8871-8903` |
| the row law: `row border-box = max(w:trHeight, cell content + rule)` | `DocxWriter.java:9361` |
| a row is charged once, by its tallest cell | `DocxWriter.java:9537-9539` |
| the engine *already* pays the wrap inside a multi-paragraph cell: `wrapExtraTw += (wrapLinesOf(...)−1) × boxTw`, paid out of the cell's paragraph gaps | `DocxWriter.java:10430-10440`, `wrapLinesOf` at 10945-10958 |
| the measure is the span minus the indent: `wrapLinesOf(cp.text, size, spanTw − pInset)` | `DocxWriter.java:10431-10433` |
| `w:tblGrid` / `w:tcW` / `w:ind` emission | `DocxWriter.java:9254-9258`, `9994`, `10469` |
| `w:sz` emission (half-points) | `DocxWriter.java:7513` |
| glyph advance `g.width = tp.getWidthDirAdj()`, size `g.sizePt` | `PdfToWord.java:2222`, `2230` |
| `rowEdge` comes from the page's **drawn rules**, not from a text measurement | `PdfToWord.java:8491-8494` |
| a cell is an ordered list of the page's own lines (`CellPara`) | `PdfToWord.java:308-338` |

Two consequences worth stating plainly:

1. **The row height is never computed from the text.** `rowEdge` is the y of the rules the page
   stroked (`PdfToWord.java:8491`); the declaration is the page's own pitch. The only text
   measurement on the cell path is `wrapsAt`, and it decides the cell's *line box*, not the row.
2. **The engine already knows the failure mode.** `DocxWriter.java:10935-10944`: "The model charges
   one line box per paragraph; the renderer charges one per WRAPPED line. The difference is height
   the writer never declared, and a table row cannot absorb it — `hRule="atLeast"` makes the row
   grow." `page-fit.py` is the one consumer that never inherited that knowledge.

## 3. The formula

```
usable_tw(p, tc) = tcW(tc) − ind_left(p)                    # tblCellMar is 0 (DocxWriter.java:9250-9253)
n(p)             = max(1, ceil( chars(p) × 0.5 × size(p) × 20 / usable_tw ))      # DocxWriter.java:8881
box_tw(p)        = max( round(EM[face(p)] × size(p) × (line/240) × 20),           # DocxWriter.java:218
                         round(0.069 × size(p) × 20) )
cell_tw(tc)      = Σ_p [ before(p) + n(p) × box_tw(p) ]
row_tw(tr)       = max( laid(d), max_tc cell_tw(tc) )       # DocxWriter.java:9361
table_tw(tbl)    = Σ_tr row_tw(tr)
```

`EM` = the table in §0, default 1.18 for an unmeasured face (the repo's own instruction, `DocxWriter.java:1172`:
"on a Latin page that is a fair estimate of the box").

### The smallest change to `page-fit.py`

Three edits, and the third is the one that does the work:

1. `para_tw` (102-104): replace the literal `1.2` with `EM[face(p)]`, face read from
   `w:rPr/w:rFonts/@w:ascii`. *On its own this changes nothing* — no table reads cell content for
   height.
2. `cell_content` (107-108): give it the cell's width and multiply the line box by `n(p)`.
3. `elem_tw` (195-196): `sum(max(laid(d), cell_content(tr)))` instead of `sum(laid(d))`.

**Keep `shave_table`'s slack on the declaration-vs-content basis it has now** (`page-fit.py:212`).
If the slack is recomputed against the wrap-aware content it falls from 1 721 to 1 691 tw on this
document — still enough for the 1 233 tw the spec asks for, but the margin is thin and the reason the
slack exists is to say how much *declaration* is above the text, which is the engine's own number.

## 4. The numbers on the section 06 segment

Measured on the repo's own copy of the bytes, `benchmarks/gv-auto/Prakashan_Print_Fidelity_Handbook.docx`,
section 06 = segment 7 (the "Multiscript setting" page): a 6-row card table (declared 7 680 tw,
3 cells/row) and a 9-row register table (declared 3 950 tw, 4 cells/row) — **15 rows, 1 1630 tw =
581.5 pt declared**, which is the case as stated. `laid` today = 11 835 tw.

| row | declared | laid | model content (1 line/para) | spec content | row charged today | row under spec |
|--:|--:|--:|--:|--:|--:|--:|
| card 0 HINDI/MARATHI/SANSKRIT | 1250 | 1260 | 1154 | 1271 | 1260 | 1271 |
| card 1 BENGALI/TAMIL/TELUGU | 1450 | 1470 | 1347 | 1333 | 1470 | 1470 |
| card 2 KANNADA/MALAYALAM/GUJARATI | 1270 | 1290 | 1150 | 1139 | 1290 | 1290 |
| **card 3 PUNJABI/ODIA/URDU** | 1270 | 1290 | **1707** | **2469** | 1290 | **2469** |
| **card 4 ARABIC/RUSSIAN/GREEK** | 1270 | 1290 | **1384** | **1945** | 1290 | **1945** |
| card 5 FRENCH/GERMAN/SPANISH | 1170 | 1185 | 1072 | 1061 | 1185 | 1185 |
| register rows 0-8 | 450/410×7/630 | 465/420×7/645 | 286…516 | 283…510 | 465/420×7/645 | unchanged |

- **Wrap lines over the 15 rows: 0** at the engine's 0.5 em/char proxy; 1 (in the TAMIL card, +33 tw)
  at per-script measured advances. *The line count is not what pays on this document.*
- Table charge: 11 835 today → **12 346** with the row law alone (+511) → **13 680** with the face
  box (+1 845 against today).
- Segment, taking the finding's own 15 238 tw baseline and transplanting the delta:
  - row law only: 15 238 + 511 = **15 749 — still 101 tw UNDER budget. The row law alone does not
    fire.**
  - row law + face box: 15 238 + 1 845 = **17 083 — over by 1 233 tw (61.7 pt).** ✔
- All 1 845 tw comes from two rows: `(2469−1290) + (1945−1290) + 11 = 1 845`. Every other row of
  section 06 is declaration-bound.

Cross-check against the measured dose: the pass would now ask for 1 233 tw; `shave_table` has 1 721 tw
of slack, so it can deliver. The measured curve is 339 tw → 11 pages, 2 200 tw → 10. **1 233 sits
inside that bracket but is pinned by neither end.**

## 5. What would falsify this, and the one measurement that tests it

**F1 (the decisive one) — the Nastaliq line box.** The verdict rests on two rows, and one of them is
Noto Nastaliq Urdu, whose Google line box is measured nowhere in the repo. Sensitivity of the segment
total to that single number:

| EM(Nastaliq) | segment | vs 15 850 |
|--:|--:|--:|
| 2.10 | 17 083 | **+1 233** |
| 1.73 | 16 535 | +685 |
| 1.555 | 16 278 | +428 |
| 1.18 | 15 721 | **−129 — spec falsified** |

**The single measurement:** one Drive render of a two-paragraph probe — two adjacent paragraphs,
`w:line="240" w:lineRule="auto"`, `w:before="0"`, `w:sz=40`, Noto Nastaliq Urdu — baseline pitch read
off the export with PyMuPDF. That is the exact probe that gave 1.555 em for NotoSerifDevanagari on
17 Dec. One document, one render, one number. If it comes back ≤ ~1.3 em, this spec is falsified on
Prakashan.

**F2 (end-to-end).** Build the document with the spec's model, let the pass shave its 1 233 tw, render
in Google. 10 pages confirms; 11 pages means either the need is under-counted or the row law is wrong.
This is one render and it is the measurement the next run must take anyway.

**F3 (already settled against).** If Google honoured the declaration even when content exceeds it,
the +511 would vanish. The 19 Dec finding measured the opposite on 041122 — *"a row above its content
is laid at its content, so no shave of w:trHeight moves a page"* — so this is not open.

## 6. What I could NOT establish

- **Google's line box for Noto Nastaliq Urdu.** Not stated anywhere in the tree. The "2.1 em" in the
  19 Dec findings is the pitch the source page *drew*, not a Google measurement.
- **Google's Latin box.** 1.18 em is a *glyph-ink box* measured at 13 pt on one document; the
  LibreOffice-side pair for Noto Sans is 1.362 em. I used 1.18 because it is the repo's own
  Google-measured constant and the one the engine already charges (`DocxWriter.java:212, 10354`).
  At 1.362 the segment is 17 206 (over by 1 356) — the choice moves the answer by 123 tw.
- **The mixed-face pair.** LibreOffice lays `descent(line above) + ascent(this line)`, 1.477 em for a
  mixed Latin/Devanagari line (15 Dec finding). Whether Google does the same is **not stated**; if it
  does, every charge here is low, not high.
- **The rule term.** The row law is `max(trHeight, content + rule)` (`DocxWriter.java:9361`). I left
  the rule out; on a fully ruled table (this one: `w:sz=8`, 1 pt inside rules) it would add ~20 tw ×
  15 rows = 300 tw, taking the prediction to 17 383.
- **The 102 pt itself.** The stated overflow is ~2 040 tw; the spec accounts for 1 233 of it (60 %).
  Where the remaining ~40 pt lives is not established by anything I read.
- **The measured build.** The copy in `benchmarks/gv-auto/` does **not** reproduce the finding's
  15 238 tw baseline — the current model reads its segment at **16 892 tw**, already over budget, and
  its section-06 padding is 1 721 tw against the finding's 2 346. The tables are identical (15 rows,
  1 1630 tw declared, 11 835 laid), so the **delta** I compute is sound, but I could not verify the
  15 238 baseline or the 2 346 tw padding on the bytes the finding measured.
- **Whether a 1 233 tw shave actually clears Google.** Not measured at that dose. 339 tw does not
  clear; 2 200 tw does. Nothing in the tree measures between them.

## 7. Why this is worth landing as a charge and not as a threshold

The 19 Dec finding already refuted the threshold form — `NEAR_BUDGET = 0.95` was written, measured
(26/47, unchanged on Prakashan, 4 documents changed for no gain) and reverted in the same run. The
dose table shows why: 96.1 % overflows here and 95.8 % does not. A percentage is not the mechanism;
`max(declaration, content)` at Google's per-line box is, and it is the mechanism the engine itself
already implements one layer down (`DocxWriter.java:10430`).
