# defeA-25 - frozen-row next-arm audit: 8 of 13 rows exhausted, 3 name one untried arm

25 Dec 2026, sub-agent 1 of 2 this run (read-only; no edits, no builds, no conversions).
Question: for each of the 13 open frozen defect-group rows, is there ONE untried mechanism that could
clear a Google check, or is the row exhausted?

Read: `ATTEMPTS.json` history per row (last 3 reasons), `findings-group.py --key <name>`, the 24/25
Dec FINDINGS files in both trees, `skip.py --status`.

| row | att/limit | verdict |
|---|---:|---|
| big:annotation | 1/10 | EXHAUSTED - only unapplied hunk is the refuted `/Text` hoist |
| big:chars-missing | 2/10 | EXHAUSTED - row-mate 0/244 moved; gap-cap refused 2 docs at both doses |
| big:column | 2/10 | ONE UNTRIED ARM: `FINDINGS/TXT-P2-RAISED.patch` (147 lines, PdfToWord.toLines raised-superscript merge) - unapplied, unmeasured |
| big:encoding | 1/10 | EXHAUSTED - attempt 1 mangled the census; live class is TXT_INDIC_CLUSTER_SPLIT (another row) |
| big:field | 2/10 | EXHAUSTED - owns no Google check; 4 of 6 patches already in tree |
| big:font | 2/10 | EXHAUSTED - whole patch 12 pages vs 9; emission-half LO refusals 0->2 (this run's attempt 2) |
| big:table | 4/10 | ONE UNTRIED ARM: v2 pre-table spacer (`w:line`->1, `w:before` kept) gated on no anchored drawing on the table's page - DocxWriter spacer emitter ~9317-9334, `SPACER_SPEND_FRAC`:160 |
| audit | 3/6 | EXHAUSTED - infra bucket, zero patches, no owned Google check |
| colour | 3/6 | ONE UNTRIED ARM (weak): route coloured text through `anchorAt()`/`frameOf()` - only 1 of 34 Google-only `13_text_colours` failures goes through `anchorBox()` |
| big:header-footer | 8/10 | EXHAUSTED - attempt 7 landed the only working lever; the rest sit above the quarter gate |
| image | 2/6 | EXHAUSTED - zip-clock lands and moves 0 documents; no Google check owns pictures |
| big:margin | 3/10 | ONE UNTRIED ARM: the same `DocxWriter.table()` `indTw` subtraction for `w:sz` 1-7 (today gated `lbSz>=8`) with a no-rewrap guard - the sz=4 case lost `23_line_pitch` on table-with-merged-cells |
| big:stamp | 1/10 | EXHAUSTED - its one arm landed; no engine patch remains |

**Top 3 by likelihood of landing next:** 1. margin, 2. table, 3. column.
Not fully judged (ledger + last files only): column, colour, stamp.
