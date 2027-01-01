# Why the exact-line-box pass loses `59_shape_anchor` on documents whose shapes do not move

**01 Jan 2027. Read-only investigation of attempt 117's four `59_shape_anchor` losses
(`404_sudoku_grid`, `600_reviewed_invoice_with_annotations`, `322_mutual_fund_factsheet`,
`legal-lineno-table-04`). Nothing under `/scratch/work/CS` was modified.**

---

## 0. The answer in one line

**A check artefact.** At HEAD, `59_shape_anchor` *judges nothing at all* on these documents: the
render's enclosing rectangle is not the source's rectangle (it differs in height by 8.35 pt on
404, by 7.2 pt on 600), so every run takes the `unjudged` branch at
`tools/p2w-bench/verify_google.py:2729-2747` and the verdict at **line 2765** reads
`not anchor_bad_pages == True` on **0 judged runs**. The pass makes the render's box *coincide*
with the source's box (404: 44 x 52.35 pt -> 44 x 44 pt, the source's own cell; 600: 23.2 -> 14.6
pt, within `ANCHOR_RECT_TOL` of the source's 16), which is the only thing `_same_box`
(verify_google.py:2533-2535) asks. The same 30 runs then become judgeable and are convicted of a
residual `dy` that is **smaller** than the error the check silently skipped at HEAD.

Nothing in the document got worse: on 404 the row pitch went 52.35 -> 44.00 (the source's 44.00)
and the text's absolute displacement fell from +38.53..+105.33 pt to a flat +18.48 pt. The
"loss" is the check acquiring a subject.

---

## 1. The mechanism

### 1.1 What the pass changed (word/document.xml, diffed HEAD vs arm)

`tools/p2w-bench/linebox.py:87` `F_FACTOR = 11.5` (1.15 em), transform at linebox.py:45-46
(`L' = F`, `before' = before - (F - L)`), applied at linebox.py:259-274.

**404_sudoku_grid** — 30 paragraphs rewritten (the 30 non-empty cells of a 9 x 9 sudoku table):

```
HEAD  <w:spacing ... w:before="570" w:after="0" w:line="13"  w:lineRule="exact"/>   x30
ARM   <w:spacing ... w:before="169" w:after="0" w:line="414" w:lineRule="exact"/>   x30
```

`570 tw = 28.5 pt -> 169 tw = 8.45 pt` (delta **-401 tw = -20.05 pt**); `13 tw = 0.65 pt ->
414 tw = 20.7 pt` (= 1.15 x 18 pt, the pass's floor). Sum preserved: 583 tw both ways.
Unchanged in both: the 9 rows carry `<w:trHeight w:val="880" w:hRule="atLeast"/>` (44 pt),
`<w:tblCellMar>` all zero, and the 51 empty-cell paragraphs (`w:line="1"`) are skipped by the
pass because they carry no run.

**600_reviewed_invoice_with_annotations** — 49 paragraphs, e.g. `w:before="241" w:line="11"` ->
`w:before="68" w:line="184"` (-173 tw = -8.65 pt), rows `w:trHeight w:val="280" hRule="atLeast"`
(14 pt).

**The shapes did not move, and cannot.** All 81 of 404's grid rectangles are
`<wp:anchor>` **page-anchored** shapes (`<wp:positionV relativeFrom="page">`, extent 44.5 x 44.5 pt,
posOffset 99.39/119.75, 143.39/119.75 ... 44 pt pitch), and all 81 sit in the single `Heading1`
carrier paragraph (the one with `w:line="340"`), which the pass does not touch — confirming the
finding's "0 `wp:anchor` inside a rewritten paragraph". The same is true of 600 (13 anchors), 322
(77) and legal-lineno (42): every anchor in all four documents is `relativeFrom="page"`.

### 1.2 What Google does with the declaration

The pass's premise ("Google charges a floor of 1.15 x size, so raising `w:line` to 1.15 em and
paying for it out of `w:before` moves no baseline") **does not hold for this paragraph**, and the
measurement is in the store:

* `benchmarks/gverify/404_sudoku_grid.json` → `displacement.out_runs`: the sudoku digits carry nine
  distinct `dy` values, **38.53, 46.88, 55.23, 63.58, 71.93, 80.28, 88.63, 96.98, 105.33**, an exact
  8.35 pt step. Matching each value's digit multiset against the source's rows ({3,5,7} at y 135.32
  is the 38.53 group; {7,8,9} at y 487.32 is the 105.33 group) identifies them one-to-one with
  source rows 1..9.
* Source row pitch is 44.00 pt, so the render's row pitch at HEAD is **44.00 + 8.35 = 52.35 pt**.
* The cell paragraph is the only content of the row and `w:tblCellMar` is zero, so Google charged
  the paragraph `52.35 - 28.50 = 23.85 pt` for its line box.

`23.85 pt = 1.325 em` at 18 pt — **above** the pass's 1.15 em floor (20.7 pt). So at HEAD Google
clamps 0.65 pt up to 23.85 pt, and in the arm it clamps 20.7 pt up to **the same 23.85 pt**. The
line box does not change; the whole 20.05 pt comes out of `w:before`, and the paragraph's bottom
edge therefore moves up 20.05 pt in Google even though `before' + line' == before + line` in the
declaration. (That is exactly what the pass wants for `18_displacement`: the row pitch 52.35 -> 44
takes the digits from +38.53..+105.33 pt to a flat +18.48 pt.)

Consequence for the row: HEAD content `28.5 + 23.85 = 52.35 > trHeight 44` → the row grows to
52.35; arm content `8.45 + 23.85 = 32.3 < 44` → the row is pinned at **44 pt, the source's cell
height exactly**.

(Google's baseline placement was measured, not assumed, from the two real Google exports already in
the tree, `tools/p2w-bench/probes/22DEC-linebox/415_base_control.pdf` and `415_probe_linebox.pdf`:
baseline origin 271.82 / 261.92 against pgMar tops 261.5 / 251.6 = **10.32 pt = 0.938 em below the
line box top in both**, although the delivered box changed 12.65 -> 13.00 pt. The baseline offset
is a property of the face, not of the box height; at 18 pt it is 16.88 pt, so the glyph bbox top
sits 0.59 pt below the line box top.)

### 1.3 What the check did at HEAD — nothing

`verify_google.py:2729` `if not _same_box(sb, gb):`. `_same_box` (2533-2535) is a 2.0 pt test on
**all four corners** (`ANCHOR_RECT_TOL = 2.0`, line 2496). At HEAD the render's enclosing rectangle
for a sudoku digit is the table's band/cell — 44 x 52.35 pt, its top at the *flow* position — while
`sb` is the source's 44 x 44 cell at y 120.0. `|y1 - y1| = 8.35 > 2.0` → **not the same box**.

Inside that branch the only conviction available is (2738-2745) `|dtx| <= 3 and |dty| <= 3 and
_box_moved(...)`. `dty` is the text's absolute displacement — 38.53 .. 105.33 pt. So every run
falls to line 2746 `unjudged += 1`. Then:

* `n_judged` stays 0 → the bad-page test at **2756-2758** never fires;
* **line 2765**: `c["59_shape_anchor"] = (anchored + lost + moved + unjudged, anchored,
  not anchor_bad_pages)` = `(30, 0, True)` → **PASS**, on zero judged runs.

The check's own comment at 2762-2764 says exactly this — "the silence of M1b read as a pass and as
a clean 0/0. Now it reads 0 of 9" — but only the *display* was fixed (the `unjudged` count was put
into the source total); the **ok** term is still `not anchor_bad_pages`.

### 1.4 What the check does in the arm — it finally has a box

In the arm the row is 44 pt, so the *flow* table's row is the source's height. And the digit has
risen 20.05 pt, so its bbox centre moves from 183.90 to **163.85** — inside the page-anchored
44.5 x 44.5 shape that sits at 99.39/119.75 .. 143.89/164.25, i.e. **the source's own cell** (source
cell 99.64/120.00 .. 143.64/164.00; every corner within 0.25 pt << 2.0). `_anchors`
(verify_google.py:768-817) takes the smallest holding shape, and the anchored cell (area 1980) beats
the assembled band (396 x 44 = 17424) — the very case its docstring at 2470-2474 describes ("a
table the page drew as one rect per cell comes back as a grid of rules, and `_shapes` assembles ...
ONE face per band").

So `_same_box(sb, gb)` is now **true**, the acquittal at 2707 is tested on `dy`
(**2701** `dy = (gy - gcy) - (sy - scy)`), and it is over `ANCHOR_TOL_PT = 3.0` (line 2495).
All 30 runs score `moved` → `n_out == n_judged` → `anchor_bad_pages.append(si)` (2758) → **FAIL**.

This was verified against the real check with a synthetic pair (`/scratch/work/synth.py`, built from
the measured geometry, run through the check's own `_shapes`/`_anchors`/`_same_box` code):
box offset by 24.76 pt → `unjudged` → pass; box coincident → `MOVED`, dy -6.28.

---

## 2. The arithmetic

`dy = (gy - gcy) - (sy - scy)` (verify_google.py:2701), tolerance 3.0 pt (2495).

**404_sudoku_grid, row 1** (source cell 99.64/120.00 .. 143.64/164.00, source digit bbox
135.32..153.32):

| term | source | HEAD render | arm render |
|---|---:|---:|---:|
| enclosing rect the check can use | cell 44 x 44 at y 120.00 | flow band 396 x **52.35** at y 144.76 (the anchored cell at 119.75 does **not** contain the digit's centre, 183.90) | anchored cell 44.5 x 44.5 at 119.75 = the source's cell within 0.25 pt |
| text bbox top | 135.32 | 173.85 (`dy18` = +38.53) | **153.80** (-20.05) |
| box centre `scy` / `gcy` | 142.00 | 170.94 | 142.00 |
| `sy - scy` / `gy - gcy` | **+2.32** | +12.96 | **+21.85** |
| **dy** | — | **not computed** (`_same_box` false, `dty` 38.53..105.33 -> `unjudged`) | **+19.53** |
| verdict | — | `unjudged` x30 -> **pass** | `moved` x30 -> **fail** |

Both renders are genuinely more than 3 pt out, so the check would have convicted either side had it
been able to compare. Against the object the check is about — the source's own cell — the text's
offset error went from **+39.58 pt** (183.90 - 142.00 - 2.32) to **+19.53 pt**: it halved, and the
check went from no verdict to a fail. (The +12.96 above is measured against the flow band, a box
that is not the source's cell; it is not a fidelity number.)

Which term moved: **`gcy`, the render box's centre — and only because the box changed identity.**
`gy` fell 20.05 pt (the `w:before` cut, delivered 1:1 by Google) while the box's centre rose only
4.18 pt (52.35 -> 44.00 halves to 4.175). Net movement of `dy` = **-15.875 pt**:
`-(20.05 - 4.175)`. But `dy` was never read at HEAD; the flip is `_same_box` false -> true, and the
check's *first* reading is +19.53 pt against a 3.0 pt tolerance.

Row 9 for comparison: HEAD text at 487.32 + 105.33 = 592.65, arm 572.60 — the per-row 8.35 pt
accumulation is gone; `18_displacement` improves from +38.53..+105.33 to a flat **+18.48**.

**600_reviewed_invoice_with_annotations** — the box shrinks with its content, so `dy` barely moves
and the flip is purely `_same_box`:
`before 241 tw = 12.05 pt -> 68 tw = 3.40 pt` (-8.65 pt); Google's charged box for the 8 pt
DejaVuSans run = 1.15 x 1.2153 x 8 = 11.18 pt in both. Row height 23.23 pt (HEAD) -> 14.58 pt
(arm), against the source's ~16 pt row:
`_same_box` HEAD = false (7.2 pt apart) -> `unjudged` -> pass; arm = true (1.42 pt apart) ->
judged. `dy` = (0.84) - (9.90) = **-9.06** in the arm; the same quantity at HEAD would have been
-9.90. A 0.84 pt change in `dy`, and a check flips.

**322_mutual_fund_factsheet** is a different route: the single rewritten paragraph is *not* in a
table (`w:before="207" w:line="13"` -> `w:before="2" w:line="218"`, surplus 10.25 pt), so nothing
is pinned; the flow below it rises 10.25 pt against 77 page-anchored shapes that do not move.
I could not reduce 322 to a number without a Google render — see section 5.

---

## 3. Verdict and the smallest correct change

**Verdict: (b) an artefact of how the check compares.** Specifically, of the check's *coverage*,
not of its arithmetic: at HEAD `59_shape_anchor` returned `ok=True` on a page where it judged
**0 of 30** runs (verify_google.py:2746 `unjudged += 1`, then **2765**
`not anchor_bad_pages`). The pass gave the check a rectangle it could compare — the source's own
cell — and the number it then read, +19.53 pt on 404 and -9.06 pt on 600, is in both cases
**smaller** than the same quantity at HEAD (+39.58 and -9.90, measured against the source's cell).
The document improved and the verdict went from pass to fail.

**The exact line of the check: 2765.**

```python
c["59_shape_anchor"] = (anchored + lost + moved + unjudged, anchored, not anchor_bad_pages)
```

**Smallest correct change** (not applied — the main run decides): a page that judged nothing and
anchored nothing must not read as ok.

```python
c["59_shape_anchor"] = (anchored + lost + moved + unjudged, anchored,
                        not anchor_bad_pages and not (anchored == 0 and unjudged))
```

With that one clause, 404 / 600 / legal-lineno / 322 fail `59_shape_anchor` at HEAD **as well as**
in the arm — the pass then loses nothing on them, because the "pass" it took away was never a
verdict. It leaves a document with no shapes at all (`anchored == 0, unjudged == 0`) reading as it
does today, which is why the guard is `and unjudged`, not `and anchored > 0`.

**Cost, stated rather than hidden:** 171 of the 244 stored records currently pass
`59_shape_anchor` (73 fail). Some unknown part of that 171 passes by the same silence, so this
change re-baselines the check and must be measured on the whole corpus before it lands; only the 90
moved documents were re-measured in the arm.

**What is *not* the right change:** widening `ANCHOR_TOL_PT` (2495). 404 would clear at 4.5 pt (the
cap of 18_displacement's own `clamp(0.35*size, 1.5, 4.5)`) but 600's -9.06 would not, and 322's
10.25 pt shift would not. A tolerance that fixes one of four losers and none of the class is a
fudge.

---

## 4. Is there a docx-visible scope predicate?

**No — not one I could find.** Measured over the 228 `.docx` the tree builds today (16 of the 244
did not convert in this pod; the admission counts below are therefore lower bounds on the 244):

| predicate (computable from `word/document.xml` alone) | admitted | 59-losers admitted | gainers admitted |
|---|---:|---|---|
| **P1** a rewritten paragraph sits in a `w:tc` whose `w:tr` has `w:trHeight hRule="atLeast"` with `val > before' + F` (the row is pinned, so cutting `w:before` moves text inside a fixed box) | **46 / 228** | 404, 600, legal-lineno, 76_devanagari_table, balance-sheet-and-profit-loss | **7** — 03_stamp_vertical_90deg, 20_numbered_list_separate_column_txtpos, 41_coloured_headings_white_bg, 600, bank-statement-5-pages, form16-part-b, legal-lineno-table-04 |
| **P2** P1 and the pass's surplus > 3 pt (60 tw) | **29 / 228** | same 5 | **6** — 03_stamp, 20_numbered_list, 600, bank-statement-5-pages, form16-part-b, legal-lineno |
| **P3** any rewritten paragraph inside a table cell | 69 / 228 | same 5 | 8 |
| **Q1** the document carries a page-anchored shape (`wp:positionV relativeFrom="page"`) | 212 / 228 | 322, 404, 600, balance-sheet, legal-lineno, script-bengali-02 | 10 |
| **P1 ∧ Q1** | 45 / 228 | 404, 600, balance-sheet, legal-lineno | 7 |
| **P2 ∧ Q1** | 28 / 228 | 404, 600, balance-sheet, legal-lineno | 6 |

Every candidate that catches the losers also admits gainers — and two of the gainers
(`600_reviewed_invoice_with_annotations`, `legal-lineno-table-04`) are *also* losers, so no
document-level predicate can even separate the sets by membership. Note also that 322 has **zero**
rewritten paragraphs inside a table cell, so P1/P2/P3 miss it by construction, and
`41_coloured_headings_white_bg` (the gainer that goes clean) has 20 rewritten paragraphs in pinned
cells with a surplus of 2.50 pt — the only thing that separates it from 404 (20.05 pt) is the
magnitude, and P2 shows that magnitude alone does not separate the sets either.

The one predicate that *would* separate them is a property of the render, not of the docx: "the
render's enclosing rectangle coincides with the source's". That is not computable before the build.

---

## 5. What was measured and what was derived

**Measured this run** (pod: corpus built, 228/244 converted, `P2W_LINEBOX=1` applied to arm copies
in `/scratch/work/lbout`):

* the document.xml diffs above; the `w:trHeight`, `w:tblCellMar`, anchor counts and posOffsets;
* the source geometry (cells, digit bboxes) from `/scratch/work/p2w/corpus/*.pdf`;
* the store's `18_displacement` dy groups and their 1:1 mapping to source rows (the 8.35 pt step);
* Google's baseline-in-line-box offset (0.938 em, fixed) from the two probe PDFs in the repo;
* LibreOffice renders of HEAD and arm for the five documents, run through the check's own code:
  404 LO HEAD 30 anchored `dy = +1.28`, LO arm 30 anchored `dy = -2.72` (LO honours `w:line`, so it
  only moves 4.0 pt); **legal-lineno LO flips 18 anchored -> 15 anchored + 3 moved**, i.e. the same
  class of flip reproduces on a renderer whose line box does change;
* the predicate admission counts in section 4;
* the synthetic confirmation in 1.4.

**Derived, not read off a record:** the arm's Google `dy` values (+19.53 for 404, -9.06 for 600)
and the arm's enclosing-box identity. The arm's Google records were reverted on 01 Jan and
`benchmarks/gverify/<stem>.json` keeps no per-check detail for 59 — the record carries only
`failed`/`passed` lists plus `18_displacement`'s `displacement` block. So the arm's 59 numbers are
reconstructed from the measured HEAD geometry plus the measured Google rules, and they are
consistent with the reported loss in both directions (the HEAD `dy` that would have convicted is
larger than the arm's in both documents).

**Not resolved:** `322_mutual_fund_factsheet`. Its one rewritten paragraph is not in a table and has
no anchor; the 77 page-anchored shapes are all in other paragraphs. The 10.25 pt flow shift against
page-fixed shapes is the same *kind* of story, but I could not establish from the store whether 59
judged nothing there at HEAD or judged and acquitted, and I did not want to assert a number I
cannot derive. `402_calendar_month_grid` (the `59_shape_anchor` loss of attempt 118) was not
examined at all.

**Open questions:**

* The arm's Google render of these five documents (or any per-check detail for 59 in the store)
  would replace the derived `dy` values with read ones; the store's record schema has no field for
  them.
* Whether making the silent pass a fail re-baselines more than the 90 moved documents — that needs
  a full-corpus Google measurement, which this pod cannot take (no Drive upload path without a
  release asset).
* Whether `59_shape_anchor`'s tolerance should follow 18_displacement's `clamp(0.35*size, 1.5, 4.5)`
  rather than a flat 3.0 pt. It is not a fix for this class (600 and 322 would still fail), but it
  is a real inconsistency and it is why 404's 4.5 pt-clearable run fails at 3.0.
