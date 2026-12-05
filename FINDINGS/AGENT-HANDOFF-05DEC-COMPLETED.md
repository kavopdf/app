# AGENT HANDOFF - 05 Dec 2026 - what is DONE, so you do not redo it

Read this before picking a pending row. Every line below is a commit or a measurement
already in the tree. If a row you pick is listed here as DONE, it is not work.

## LANDED IN app/ - do not re-derive, do not re-land

| commit | what | verified |
|---|---|---|
| 0f1abfc | blank lines: the pitch guess and the table's lastY | 7,610 blank lines removed, non-blank lines byte-identical in 244 of 244 |
| 5f025c3 | widget appearance text + superscript fold | 601 missing token 1 -> 0, journal rows 44/60 -> 47/60 |
| b8447c4 | row-per-line: appendTable and appendPara join a row's cells | row integrity 55.8% -> 87.3% |
| b98fdb5 | superscript weld (mc2 on one line) | 87.3% held, mc2 inline |
| c4a5d85 | txt-rows ruler: baseline, not bbox top | 87.3% -> 88.4%, 123 -> 132 documents |
| d2c03a7 | t02 pairs against drawn CELLS, ink-x not bbox-x | 229 pass / 0 fail, 0 order inversions (was 2) |
| c0babcca | 0 applicable now reads NOT MEASURED, not PASS | the 8 scanned documents |

## MEASURED - do not re-measure

- The 8 documents `hand-note-*` and `scan-*` have **zero extractable text**: pdf_chars=0,
  txt_bytes=0, txt_chars=0. They are scans. They are NOT clean and no check applies to them.
  They need OCR, not a .txt patch. That is the row, and it is now honestly reported as
  NOT MEASURED.
- The row-integrity ruler was measuring the bbox TOP, not the baseline. Fixed in c4a5d85.
  The old 87.3% was wrong; the number is 88.4% (8,465 of 9,572 rows, 132 documents whole).
- `87.3%` vs `89.0%` was never a build difference. 89.01% is exactly what the tool prints on the
  first 202 manifest documents. The corpus grew.
- `33_filter_chain_reversed` is NOT one of the 244 - it is a torture fixture outside
  benchmarks/RANKING.csv.

## PATCHES THAT EXIST BUT ARE NOT LANDED - they conflict, rebase them, do not re-derive

Every one below was written against a tree before b8447c4 and now conflicts with TxtWriter.java
or verify_txt.py. The measurement in its FINDINGS file is still valid; only the diff is stale.

- FINDINGS/TXT-ROW-89PCT-WRITER.patch + TXT-ROW-89PCT-VERIFIER.patch
  Claimed 89.0% vs the landed 88.4%, +17 documents. Re-measure it against the current tree
  before trusting the delta - the landed writer is no longer the one it beat.
- FINDINGS/TXT-INDIC-ENGINE.patch - clean apply, but changes 136 of 244 .docx.
  Two agents are measuring whether those 136 improve or regress. DO NOT LAND IT until that
  verdict exists.
- FINDINGS/TXT-P1-WIDGET.patch, TXT-P2-RAISED.patch, TXT-P3-JUSTIFIED.patch, TXT-P4-INSTRUMENT.patch
  The P1/P2 pair fixes the 601 tick and the journal footnote; P3 fixes a justified word gap
  (6.071291 Tw -> every gap 8.30 pt against a 6 pt floor). P4 is required by P1.
- FINDINGS/TXT-T02-UNIQUE-PAIRING.py - reference implementation, needs a coverage policy.

## KNOWN-OPEN, no patch exists

- PUSH-RIGHT: a cell whose text overruns its x-extent pushes the next cell right. 105 of 213
  bad t02 pairs (49%). `360_restaurant_menu` reads 100% on 9 pairs while 60 cells are 28
  columns off. Three agents are on it now.
- residual ~1,200 split rows, dominated by `page.columns = 2` misdetection on single-column
  tables. 041122-Account_Opening_Form is 214 of them. Two agents are on it now.

## WHAT THIS MEANS FOR YOU

If `pending.py` shows a row whose subject is listed above as DONE or MEASURED, close it by
recording the measurement, not by redoing the work. The three-stage order in your prompt still
holds: the 24 non-fixing items, then the 40 document rows, then new classes.
