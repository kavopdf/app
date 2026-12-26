# defect-group-big:encoding attempt 3/10 — the table-row re-telling is removable, and removing it crosses 13_text_colours' 10 % floor

26 Dec 2026, fixer (owner of the pipeline). Stage B, frozen row `defect-group-big:encoding`
(2/10 -> 3/10). **Outcome: REVERTED — a Google check was lost.**

## What was tried

`Prakashan_Print_Fidelity_Handbook` page 10 emits its RECORD OF ISSUE right-hand field column
twice: the 8x2 field grid (blocks 6/7 of `FINDINGS/29NOV-PRAKASHAN-DUP-TABLE.md`) and a 6x3 table
(TBL#1, rect 307..555 x 158..429) built by the other whitespace reader. Measured on HEAD with
`TableDump` + a debug print: the 6x3 table owns 10 lines, of which **8 are already inside the 8x2
grid** and 2 (the "Seal. Circular, 41 mm ..." caption) are its own.

The change (`FINDINGS/26DEC-encoA-01-ENCODING-ATTEMPT-3-dropRetellings-rows-REVERTED-26DEC-fixer.patch`,
+74 lines, `PdfToWord.java` only): a new `dropRetellings(tables, lines)` after the outer-box drop —
walk tables largest-ink-first, drop a table whose every line is already inside a kept table, and
for a partial re-telling drop the **rows** whose every line is held elsewhere (`dropRow` keeps the
per-row lists aligned: rows, paras, spanC, spanR, cellX, cellR, cellXPage, cellY, fonts, sizes,
colors, bolds, italics).

## Measured

| | HEAD | arm |
|---|---:|---:|
| `word/document.xml` moved | — | **1 of 244** (Prakashan only, 8180b764 -> 8d7091b1) |
| .txt `t12_word_invention` on Prakashan | 89 surplus chars | **0** (verify_txt: 10/12 passed, only `t01_word_accuracy` 98.6 left) |
| .txt clean | 241 | 241 (0 newly failing, 0 newly clean) |
| **Google** Prakashan | **29/47** | **28/47 — `13_text_colours` newly FAILS** |
| LibreOffice Prakashan | 30/47 | 30/47 |
| Google clean / LO clean / refused | 28 / 75 / 0,0 | 28 / 75 / 0,0 |

Detail line: `13_text_colours: the share of the text a colour carries moved by more than 10 % of
the document: #1A1A1A -10.8 %`. A read-only sub-agent computed the table: the render holds 11,740
of the source's 22,333 characters, #1A1A1A is 52.24 % of the source and 41.41 % of the arm render
(-10.83 points, floor 10 %). Reconstructing HEAD by adding the 106 removed characters back gives
-10.69 — still over the floor — so the loss is **not** caused by the 96 characters removed; the
arm's render changed more than the text it dropped (the caption left the table cell, page 10
re-flowed). No narrower form of the change clears it: keeping the caption in a cell is 0.00 points.

## Why it is not landed

The rule is Google primary and no document gets worse; the document lost a check. Reverted:
`PdfToWord.java` to HEAD, engine rebuilt 658d89848a3cca19, corpus reconverted 244/244,
`corpus-changed --record` 0 changed, both gverify records restored from git, `restamp_txt` clean,
`gverify --report` google 28 / LO 75 / refused 0 of 244 both.

## What it proved for the next run

* The duplicated field block on Prakashan p10 IS a row-level re-telling, and a model-level drop
  removes it and takes `t12_word_invention` to 0 surplus. The lever is real; the cost is
  13_text_colours, not the duplicate text.
* The next attempt on this row must first measure HEAD's own colour-mass deviation for
  Prakashan (one Google export of the HEAD bytes) to know how far from the 10 % floor HEAD sits.
