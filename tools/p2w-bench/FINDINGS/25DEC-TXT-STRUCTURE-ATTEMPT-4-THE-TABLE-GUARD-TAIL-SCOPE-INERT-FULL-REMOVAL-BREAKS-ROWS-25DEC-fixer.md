# 25 DEC (fourth run) — `defect-group:txt-structure` attempt 4 of 6: the table guard — tail scope inert,
# full removal clears one t16_columns and breaks four of that document's own rows

Fixer slot 13:19 IST (25 Dec). Stage B. Frozen row `defect-group:txt-structure`, **attempt 4 of 6**.
Outcome: **reverted**.

## The lead

`FINDINGS/24DEC-AGENT-TABLE-TXT-READ.md` names the exact site:
`TxtWriter.pageOrderByColumn()` returns the page untouched on the first `PdfToWord.Table`
(`TxtWriter.java:788`), so no page carrying a table can be reached by the column reorder. The five
documents failing `t16_columns` all carry a table.

Baseline measured this run: `txt-structure.py --corpus /scratch/work/p2w/corpus /scratch/work/p2w/out`
-> **244 measured, 26 fail at least one check**, t16_columns on 65_two_col_full_width_figure_caption,
68_journal_wide_table_spanning, Prakashan_Print_Fidelity_Handbook, eq-mixed-06,
report-2col-table-spanning-both-columns; row integrity 8413 of 9572 (87.9%); .txt clean 240 of 244.

## Variant A — a table at the TAIL no longer ends the reorder (inert)

Tables are collected instead of returning; a paragraph after a table still returns the page; the
tables are appended to `out` where they stand. Built (8 s), txt corpus reconverted 244/244,
txt-structure **26 -> 26**, same five documents. None of the five carries its table at the tail.

## Variant B — the guard removed entirely (clears one, breaks its rows)

Every paragraph is collected whatever the tables do; the tables are appended after the columns.
Built, reconverted, txt-structure **26 -> 25**: `report-2col-table-spanning-both-columns` clears
`t16_columns`. Row integrity 8413/9572 (87.9%) -> **8405/9572 (87.8%)**, and the gate refuses it:

    regress-txt-gate.sh --jobs 4   ->  GATE FAILED
      report-2col-table-spanning-both-columns
        [rows] 25/35 intact -> 21/35 intact   (rows_became_broken: 4)

The one document the arm clears is the one whose rows it breaks. `.txt` clean is 240 of 244 on both
arms — t15-t18 are not in `verify_txt.py`'s twelve checks.

## State at the end

`TxtWriter.java` restored, engine rebuilt, txt corpus reconverted at HEAD `c52bbfc6`, txt-structure
**26**, rows **8413 of 9572 (87.9%)**, the txt store restored to HEAD, `regress.py --check` PASS.
Row `defect-group:txt-structure` now **4 of 6**.

**Next angle:** the guard is not the whole blocker — the four remaining t16 pages need the table kept
at its own position inside the reorder, not appended after the columns.
