# 26 DEC — `defect-group-big:encoding` attempt 6/10: drop the duplicate CELL of the earlier table (keep the later table's standalone lines) — t12 89 → 0, t08 population GROWS 268 → 275, and the txt gate refuses 4 ROWS

**Run:** fixer, 27 Dec 00:56 IST slot · **Row:** `defect-group-big:encoding` (5 → 6 attempts) ·
**Outcome: REVERTED** · Stage B (Google refused 0 of 244, LibreOffice refused 0 of 244, snapshot 7 open).

## The arm — the other half of attempt 4's pair, named in attempt 4's own finding

Attempt 4 (26 Dec 16:53 UTC) dropped the LATER table's rows (TBL#1) on
`Prakashan_Print_Fidelity_Handbook` page 10: t12_word_invention 89 → 0, but the txt gate refused
the t08 partner population 268 → 263. Its finding named the unbuilt variant:

> drop the duplicate **cell** (the grid row's right cell) and keep the retold table's standalone
> lines ... That variant was not built this run.

This attempt builds that variant. Change, `app/src/main/java/com/kavopdf/app/engine/TxtWriter.java`
only (98 lines added, no other file touched):

* `reToldCells(List<Object> blocks)` — per page, for each pair of tables (A earlier in page order,
  B later) whose boxes **overlap** (`boxesOverlap`: no NaN, both axes intersect), collect the set of
  trimmed lines B writes; a cell of A whose every non-empty line is in that set is marked
  `"ri,ci"` and left out of the row.
* `appendTable(..., Set<String> drop)` skips those cells in both the numeric end-column pass and
  the row pass (`parts[ci] = new String[]{""}`).
* The geometry gate is the one attempt 4 measured: the text-only form lost 041122-Account_Opening_Form
  and Account_Opening_Form_Fillable_filled a check on the D D M M Y Y Y Y date box.

On Prakashan page 10 that turns TBL#0 (the 2-column field grid) into its left column and keeps
TBL#1 (the right-hand list) as standalone lines — the source's own reading order:

```
        DOCUMENT TITLE
        Print Fidelity Handbook
        DOCUMENT IDENTIFIER
        PFS-2026-ED1
        ISSUED TO
        Central Registry, Mumbai
        NUMBER OF COPIES
        250 — numbered 001 to 250

                                                                DATE OF ISSUE
                                                                27 November 2026
                                                                TIME, IST
                                                                11:42
```

## Measured

* Engine built 8 s (txt fingerprint `05cd904280b00261` → `59a8787ea100fa25`; docx fingerprint
  `658d89848a3cca19` unchanged — scope.py: `scope: txt`, a TxtWriter change cannot move a .docx byte).
* Corpus re-converted 244/244 (`corpus-slice.py --force -j 4`, 3 slices).
* `restamp_txt.py --run` → `--apply`: **244 scored | 1 check newly clean, 0 newly failing |
  .txt clean 242 → 242** (`Prakashan_Print_Fidelity_Handbook` `t12_word_invention` FAIL → PASS;
  `t01_word_accuracy` 98.6 still fails — a different fault).
* `regress.py --check`: **PASS** — "scope of the change: txt ... txt: no document worse than baseline ...
  debt ratchet: no document joined or deepened the debt ... google-safe: PASS".
* `bash tools/p2w-bench/txt-gate/regress-txt-gate.sh --baseline-from-txt /scratch/work/p2w/out`:
  **GATE: FAIL** —

```
REGRESSED: 1 document(s)
  Prakashan_Print_Fidelity_Handbook
    [rows] 381/471 intact -> 377/471 intact
        rows_became_broken: 4
          p9 y168.8  DOCUMENT TITLE DATE OF ISSUE
          p9 y180.8  Print Fidelity Handbook 27 November 2026
          p9 y196.9  DOCUMENT IDENTIFIER TIME, IST
          p9 y208.9  PFS-2026-ED1 11:42
```

  The gate's other two numbers **improved** and are INFO only: `t08` population **268 → 275** (grew)
  and `t02` population **699 → 706** (grew) — so this arm does NOT repeat attempt 4's population
  refusal. The one refusal is `rows`: the gate requires the source's row text
  (`DOCUMENT TITLE DATE OF ISSUE`, one baseline, `gate_metrics._row_integrity` = substring test on
  the whole .txt) to survive in the .txt, and dropping the right cell removes it.

## What it proved for the next run

1. **The duplicate is load-bearing for TWO gates at once.** HEAD's .txt writes the block twice: the
   grid row (`DOCUMENT TITLE ... DATE OF ISSUE`) and the standalone list. The txt gate's `rows`
   metric needs the row; t08's partner population needs the standalone line; `t12_word_invention`
   counts the surplus. Drop the later table (attempt 4) → population 268 → 263. Drop the earlier
   table's duplicate cells (this attempt) → population 275 but `rows` 381 → 377.
   **Both directions of the retelling are refused by the txt gate.**
2. The t08 population objection of attempt 4 is a consequence of dropping the WHOLE retold row; the
   cell-drop direction fixes it (268 → 275) but costs the 4 rows. No third arm in TxtWriter was
   found: the only remaining way to remove the surplus without touching either gate is to change a
   gate, which this row does not own.
3. The arm is narrow: the txt gate compared all 244 and named exactly one document, Prakashan.

## State left in the tree

`TxtWriter.java` at HEAD (patch reverted); engine rebuilt at HEAD (txt `05cd904280b00261`, docx
`658d89848a3cca19`); corpus 244/244 re-converted at HEAD; `restamp_txt --run --apply` → 244 scored,
`RANKING-TXT.csv` = HEAD (242 of 244 clean, Prakashan t01+t12, eq-inline-01 t01); `regress.py --check`
PASS; `snapshot.py` 68 frozen / 7 still open (column, encoding, field, font, table, image, stamp).
