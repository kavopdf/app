# Agent read: the .txt row-integrity metric and t16_columns are not in conflict - the row-merged shape passes both

**24 Dec 2026 · sub-agent 1 of 2 this run · read-only, no commits · reported by the fixer**

Question: does the .txt gate's row-integrity metric (gate_metrics.py `_rows`: words sharing a
baseline are one row; intact when its words, in x order, are contiguous inside one .txt line) make
any two-column reorder impossible, or is there an output shape that satisfies both it and
`t16_columns`?

Findings (the agent's own numbers; not re-measured by the fixer):

* The rows that break are the ones `appendPara` welds onto one .txt line at HEAD via its
  same-baseline merge (`TxtWriter.java:1349` `sameRow`); splitting the paragraph into a left Piece
  and a right Piece is what tears them apart. On `315_gazette_notification` they are y72.0
  `PUBLISHED BY AUTHORITY` + `No. 142] NEW DELHI...`, y92.0 `(1) (2) (3)`, y171.2 `further to amend
  the Warehousing` + `months", the words "one month" shall be`, y721.9 `[No. 4/2/2024-WDRA]` +
  `RAJESH KUMAR, Jt. Secy.`.
* The conflict is structural only for a strict column-major reorder. t16 tests INDENT alternation,
  so a row-merged shape (left text, padding, right text on one line) passes both - the agent
  simulated 315 → 21/21 rows and t16 PASS, 62 → 31/31 PASS, magazine → 35/35 PASS.
* Smallest code site: `pageOrderByColumn` emits `new Piece(p, leftLines)` and
  `new Piece(p, rightLines)` separately (`TxtWriter.java:1007-1016`) and `appendPara` filters by
  `only`; a whole-para piece (`new Piece(p, null)`) keeps the row.
* The agent did not rebuild the engine - the patched numbers are simulated, not measured.

This is the basis of the landed attempt 3 (`24DEC-TXT-STRUCTURE-ATTEMPT-3-...-fixer.md`), which
emits straddling paragraphs whole on the relaxed branch and measured the real engine.
