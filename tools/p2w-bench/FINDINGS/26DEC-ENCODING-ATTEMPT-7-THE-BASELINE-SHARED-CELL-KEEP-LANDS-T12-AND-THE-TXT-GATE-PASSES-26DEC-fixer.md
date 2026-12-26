# 27 DEC — `defect-group-big:encoding` attempt 7/10: a cell the page draws on a SHARED baseline stays in its row, a cell it draws on its own goes — t12 89 → 0 and the txt gate PASSES

**Run:** fixer, 27 Dec 00:56 IST slot · **Row:** `defect-group-big:encoding` (6 → 7 attempts) ·
**Outcome: KEPT (landed)** · Stage B (Google refused 0 of 244, LibreOffice refused 0 of 244,
snapshot 7 open).

## The arm — the third reading of the Prakashan page-10 retelling

Prakashan_Print_Fidelity_Handbook page 10 draws the RECORD OF ISSUE block twice: a 2-column grid
(TBL#0, 39.7..406.1 x 168.8..265.5) and, over it, a one-column list (TBL#1, 307..555 x 158..429)
of the same lines. HEAD writes both → `t12_word_invention` 89 surplus chars.

Two arms were already measured and refused by the txt gate:

| arm | what it did | t12 | rows | t08 partners |
|---|---|---|---|---|
| 4 (26 Dec) | drop the LATER table's rows | 0 | 381/471 | 268 → **263** |
| 6 (27 Dec, this slot) | drop the EARLIER table's duplicate cells | 0 | **377/471** | 268 → 275 |
| **7 (this attempt)** | the gate's own distinction | **0** | **381/471** | **268 → 275** |

The distinction is the gate's own (`txt-gate/gate_metrics.py:114` keys a row on
`round(baseline, 1)`): a cell the page draws on the SAME baseline as another, non-empty cell of its
row is part of a row and must be written as that row; a cell drawn on its own baseline is a
separate reading and its duplicate cell can go.

Change, `app/src/main/java/com/kavopdf/app/engine/TxtWriter.java` only (scope.py: `scope: txt`,
docx fingerprint `658d89848a3cca19` unchanged):

* `ReTold` — two identity maps: `cells` (cells to leave out of an earlier table, key `"ri,ci"`)
  and `lines` (lines to leave out of a later table, keyed by trimmed text).
* `reToldCells(List<Object> blocks)` — per page, for each pair of tables (A earlier in page order,
  B later) whose boxes **overlap** (`boxesOverlap`, no NaN), a cell of A whose every non-empty line
  is a line B writes is a duplicate. If `rowSharesBaseline(a, ri, ci)` (another non-empty cell of
  the row within 0.15 pt — the shared pairs measure 0.0 pt, the unshared pairs 0.3 pt) the cell
  STAYS and its lines are dropped from B; otherwise the cell is dropped from A.
* `appendTable(..., Set<String> drop, Set<String> dropLines)` — the marked cells are skipped in both
  passes, and a marked line is removed from its cell's `parts` before the row is placed.

The result on page 10 (the source's own row structure):

```
        DOCUMENT TITLE                                          DATE OF ISSUE
        Print Fidelity Handbook                                 27 November 2026
        DOCUMENT IDENTIFIER                                      TIME, IST
        PFS-2026-ED1                                             11:42
        ISSUED TO
        Central Registry, Mumbai
        NUMBER OF COPIES
        250 — numbered 001 to 250
                                                                CLASSIFICATION
                                                                Confidential — specimen
                                                                REVIEW DUE
                                                                26 November 2027
```

## Measured

* Engine built 8 s (txt fingerprint `05cd904280b00261` → `83eae0ab75e3ebc8`; docx fingerprint
  `658d89848a3cca19` unchanged).
* Corpus re-converted 244/244 (`corpus-slice.py --force -j 4`, 2 slices).
* `restamp_txt.py --run` → `--apply`: **244 scored | 1 check newly clean, 0 newly failing |
  .txt clean 242 → 242** — `Prakashan_Print_Fidelity_Handbook` `t12_word_invention` FAIL → PASS,
  `t01_word_accuracy` (98.6) still fails — a different fault, 14 missing characters.
  Failing .txt documents after the change: Prakashan `t01`, eq-inline-01 `t01` (unchanged count).
* `regress.py --check`: **PASS** — "scope of the change: txt ... txt: no document worse than
  baseline ... debt ratchet: no document joined or deepened the debt ... google-safe: PASS".
* `bash tools/p2w-bench/txt-gate/regress-txt-gate.sh --baseline-from-txt /scratch/work/p2w/out`:
  **GATE: PASS** (244 compared) — "no document got worse on rows, t02, t13, t08 or pushed cells";
  IMPROVED 2 documents (pre-existing against the 05 Dec baseline): 400_comic_page_speech_bubbles
  rows 14 → 15, legal-pleading-us-02 t08 fail → pass.
* Blast radius: the txt gate compared all 244 and named exactly one document changed, Prakashan —
  only document in the corpus with an overlapping table pair.

## Why this is not a gate change

Nothing in `tools/p2w-bench/` was touched: the arm satisfies the gate's own three quantities
(rows intact, t08 partner population not shrunk, t12 no surplus) at the same time. The population
grew 268 → 275 because the standalone lines of the later table survive where they are not
duplicates of a kept row cell.

## State left in the tree

`TxtWriter.java` carries the change (uncommitted until this commit); engine rebuilt at
txt `83eae0ab75e3ebc8`, docx `658d89848a3cca19`; corpus 244/244 re-converted; `restamp_txt --apply`
→ RANKING-TXT.csv 242 of 244 clean (Prakashan t01, eq-inline-01 t01); `regress.py --check` PASS;
txt gate PASS; `snapshot.py` 68 frozen / 7 still open (column, encoding, field, font, table, image,
stamp); Google clean 28 of 244, LibreOffice clean 75 of 244, refused 0 of 244 on both gates.
