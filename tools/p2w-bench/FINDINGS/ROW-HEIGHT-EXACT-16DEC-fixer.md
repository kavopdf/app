# THE ROW-HEIGHT "exact" ARM IS REFUTED ON BOTH RENDERERS: IT CLIPS IN LIBREOFFICE AND IT PUSHES ROWS IN GOOGLE

**16 Dec 2026 · fixer slot 02:50 → running IST · STAGE A · engine `7cef7b3b4a2da27c` (unchanged; the arm was
built, narrowed, measured and reverted)**

This is the arm two findings named as the next one to build:

* `FINDINGS/12DEC-THE-CELL-LINE-BOX-CLEARS-320-IN-GOOGLE-AND-COSTS-53-LO-DOCUMENTS-fixer.md`: *"`w:trHeight
  hRule="exact"` is honoured by both readers and clips what a row cannot hold … That is the next arm, and it is
  the only one left that can clear a Google refusal without moving a LibreOffice baseline."*
* `FINDINGS/AUTO-SLACK-ARM-CLEARS-TWO-GOOGLE-REFUSALS-AND-COSTS-EIGHT-DOCUMENTS-16DEC-fixer.md` §4b/§4c: the three
  construct defects that together clear `300_prescription_rx`, none of which is a gap shave.

**It does not work, and this file says exactly why, with numbers.** Google refused 9 before this run and 9 after.
Nothing is landed.

---

## 1. The numbers this run started on, read live

    python3 tools/p2w-bench/gverify.py --report | head -4
      244 verified | 13 pass every check offered | 222 fail at least one | 9 refused (page count)
      on the engine in the tree (7cef7b3b4a2da27c): google 244 of 244, libreoffice 244 of 244
      refused (page count), both gates: google 9 of 244, libreoffice 0 of 244

    python3 tools/p2w-bench/pagecount.py
      041122-Account_Opening_Form                     9  12  9  +3  G-REFUSED
      300_prescription_rx                             1   2  1  +1  G-REFUSED
      330_cad_drawing_sheet                           1   2  1  +1  G-REFUSED
      Account_Opening_Form_Fillable_filled            9  12  9  +3  G-REFUSED
      Prakashan_Print_Fidelity_Handbook              10  12 10  +2  G-REFUSED
      eq-matrix-05                                    1   2  1  +1  G-REFUSED
      itr-computation-with-slab-table                 1   2  1  +1  G-REFUSED
      price-list-right-aligned-amounts                1   2  1  +1  G-REFUSED
      script-devanagari-heavy-08                      1   2  1  +1  G-REFUSED

LibreOffice refuses none of them. **All nine are Google-only refusals**, so every one of them is a page
Google lays taller than the source and LibreOffice does not.

---

## 2. The construct

`DocxWriter.java`, the ordinary table row path (the layout-table path at `:4306` already writes `exact`). At HEAD
the row is written

```java
inner.append("<w:trPr><w:trHeight w:val=\"").append(rowHeightTw)
     .append("\" w:hRule=\"atLeast\"/><w:cantSplit/></w:trPr>");
```

and the arm changes `atLeast` to `exact`. `rowHeightTw` is the page's own drawn row extent, and every cell
paragraph is written `w:lineRule="exact"` with its own `w:before`, so in a reader that honours exact the
declaration is the content height and the row cannot be laid taller. The `w:trPr` has to be written **after** the
cells are built, because the guard below reads the cells; it is inserted at a recorded offset inside the row.

---

## 3. Arm 1 — the blanket cap. REFUTED: it CLIPS in LibreOffice.

One build, the nine converted, `soffice --headless --convert-to pdf`, page counts and **extracted character
counts** against the HEAD render of the same nine.

| document | pages src/HEAD/arm | chars HEAD → arm | |
|---|---|---|---|
| 041122-Account_Opening_Form | 9 / 9 / 9 | 51501 → **51486** | **CLIPPED** |
| Account_Opening_Form_Fillable_filled | 9 / 9 / 9 | 51615 → **51568** | **CLIPPED** |
| Prakashan_Print_Fidelity_Handbook | 10 / 10 / 10 | 23426 → **23404** | **CLIPPED** |
| eq-matrix-05 | 1 / 1 / 1 | 695 → **642** | **CLIPPED** |
| the other five | unchanged | unchanged | ok |

The page counts do not move, so this would have looked like a clean arm to a page-count-only check. It is not:
**four documents lose characters**, and one of them (`eq-matrix-05`) loses 53 of 695. The `w:trHeight` under
`hRule="exact"` is a hard cap, and a row whose cell the model cannot bound - a picture inside the cell, or a cell
that re-wraps under the column's own width - has its content cut off.

## 4. Arm 2 — the narrowed cap. LibreOffice clean, GOOGLE WORSE.

Four guards, each a property of the row rather than of a document:

1. no `<w:drawing` and no `<w:pict` anywhere in the row;
2. no `<w:ind` in the row (the in-cell indent is a narrower *measure*, and a re-wrapped cell is taller than the
   model's sum - this is the defect `clampWrapInset` at `:10620` documents);
3. the page measured this cell's text (`cellRTw`) and it fits the column it is written in
   (`insetTw + textR <= spanTw`); a cell the page did not measure is not capped;
4. `rowHeightTw >= rowContentTw` - the declaration really is at least the content the writer emitted.

Measured on the same nine:

| document | pages src/HEAD/arm | chars HEAD → arm |
|---|---|---|
| all nine | identical to HEAD on every one | **identical on every one** |

**LibreOffice: no page moves, no character lost, all nine `.docx` changed.** That is the leg the 12 Dec finding
said this construct would be safe on, and it is.

### 4a. And then Google refuses every one of them anyway, and makes three of them worse

Nine renders through Drive, one `upload` per document, `gpage-local.py --keys`, one fresh export each:

| document | src | HEAD Google | arm Google | verdict |
|---|---:|---:|---:|---|
| 041122-Account_Opening_Form | 9 | 12 | **14** | **WORSE** |
| Account_Opening_Form_Fillable_filled | 9 | 12 | **14** | **WORSE** |
| Prakashan_Print_Fidelity_Handbook | 10 | 12 | **19** | **WORSE** |
| 300_prescription_rx | 1 | 2 | 2 | unchanged |
| 330_cad_drawing_sheet | 1 | 2 | 2 | unchanged |
| eq-matrix-05 | 1 | 2 | 2 | unchanged |
| itr-computation-with-slab-table | 1 | 2 | 2 | unchanged |
| price-list-right-aligned-amounts | 1 | 2 | 2 | unchanged |
| script-devanagari-heavy-08 | 1 | 2 | 2 | unchanged |

**Google refused 9 → 9.** Three documents worse, none cleared. The engine was reverted and
`regress.py --check` passes on the full corpus.

---

## 5. Why it is worse, and it is not a tuning error

**A `cantSplit` row that cannot fit its content inside the declared height is not clipped by Google - it is
moved, whole, to the next page.** `atLeast` let the row grow and kept the page; `exact` forbids the growth, and
the row that no longer fits is pushed. That is exactly what the three multi-sheet forms did: `041122` 12 → 14,
`Fillable` 12 → 14, `Prakashan` 12 → 19. LibreOffice, which honours the declaration and whose cell paragraphs are
all `exact`, never needs the growth, so its page count does not move at all - which is why this arm looks clean on
the renderer the user does not open and is broken on the one they do.

The two readers want opposite declarations for the same row, and it is the same structural conflict the 15 Dec
floored-line finding recorded for `w:line`:

    w:trHeight hRule="atLeast"  -> LibreOffice: correct     Google: grows the row, drifts the page
    w:trHeight hRule="exact"    -> LibreOffice: correct     Google: pushes the row to the next page

There is no third value of `w:hRule`.

### 5a. And the declaration itself is quantised in Google, so no value can hit a drawn pitch

This is the part that closes the family rather than just this arm. Google lays a declared `w:trHeight` at

    laid_pt = (round(declared_pt / 0.75) + 1) * 0.75        (the engine's own laidTw(), :120)

so the height Google lays is always a multiple of 0.75 pt - one pixel - and **it is always the bucket ABOVE the
declaration**. A page that drew its rows at a pitch that is not a multiple of 0.75 pt cannot be reproduced by any
declaration: declaring the pitch lays one bucket too tall (that is the rung's whole reason to exist), and
declaring one bucket lower lays one bucket too short in LibreOffice, which honours the declaration under
`atLeast`. The residual error is up to 0.75 pt per row and it accumulates down a table, and that is irreducible
from the declaration side.

So the row-height family is closed on both legs:

* **`atLeast`** — Google grows every row by the cell's own line box plus the bucket; measured this run as
  `+4.5 pt/row` on `300_prescription_rx`'s medicines table, `+8.8 pt/row` on its patient table, `+7.4 pt/row` on
  all 30 rows of `bus-timetable-station-left-times-right` (the 15 Dec per-element audit).
* **`exact`** — LibreOffice clips (this run, 4 of 9) or Google pushes the row (this run, 3 of 9).
* **the rung** (`ROW_RUNG_UNDER_TW`, one bucket under) — costs LibreOffice 0.5 pt per row, accumulating, which is
  why it is capped at `ROW_RUNG_MAX_ROWS = 10` and why the blanket form was refused on 27 Nov.

**Do not build a fourth variant of this family without a measurement that shows a reader laying a declared row
height at the declaration.** Google's staircase is the reason there is none.

---

## 6. What was built and measured, in one table

| arm | construct | LibreOffice | Google | verdict |
|---|---|---|---|---|
| 1 | `hRule="exact"`, blanket | pages identical, **4 of 9 lose characters** | not rendered | **REFUTED - clips** |
| 2 | `hRule="exact"`, narrowed to 4 row guards | pages identical, **0 characters lost** | **9 refused, 3 worse** (12→14, 12→14, 12→19) | **REFUTED - pushes rows** |

Patches landed: **0**. Rows closed: **0**. Attempt recorded in `ATTEMPTS.json` as attempt 14 on
`page-count:300_prescription_rx`, `reverted`, `moved: 0`.

---

## 7. What is still true, and where the next run should look

1. **The nine are Google-only refusals and the drift is in the cells, not the pitch.** The 15 Dec per-element
   audit measured `A cell line box` as the construct on 8 of the 9, and the per-row growth is 3.1 to 8.8 pt. The
   cell's box is `w:line` under `lineRule="exact"`, which Google does not implement, so Google lays the face's
   own line and charges `w:before` on top.
2. **Every construct that removes that charge moves the LibreOffice baseline** - `pitchinline` (before → line)
   keeps the advance and moves the baseline by `0.8 * before`; measured 9 Dec and 12 Dec, 53 documents worse.
   `advance` (the 15 Dec auto construct) keeps the identity but only on a one-sheet source and touches ~180
   documents, which is a full-corpus Google re-measure, not a slot's work.
3. **The one defect that is NOT in the paragraph** is the column: `041122`'s UHID cell is 80.8 pt wide for text
   the page drew 79.8 pt wide, and 1 pt of slack wraps it in Google and not in LibreOffice (10.4 pt). That is
   worth 13 % of `300_prescription_rx`'s 79 pt and it is a *width* fix, so it does not touch a baseline. It
   cannot clear a refusal on its own.
4. **`300_prescription_rx` needs 79 pt and the accounting is 30.8 (the `w:line=477 auto` floor, which is the
   banned `w:lineRule` family) + 22 (two paragraphs that draw nothing in LibreOffice and a full line in Google)
   + 10.4 (the column).** With the first of the three closed by the 15 Dec finding, the remaining two are 32 pt.

## 8. What would prove this wrong

1. A Google render of the narrowed arm in which one of the nine drops a page - that would mean the push is not
   universal and the guard set above is the wrong cut.
2. A `w:trHeight` declaration that Google lays at exactly the declaration (falsifying §5a's staircase) - that
   would reopen the family with a real construct.
3. A LibreOffice render of the blanket arm that loses no characters on any of the 244 - that would mean the four
   clips above are my byte edits rather than the construct. They are not: the arm is an engine build, and the
   chars were counted from its own `soffice` output.
