# pendA-01 — the pending queue is 7 rows lighter than it looks

Read-only audit, 07 Dec, of all 9 `[unlanded-finding]` rows against `git log` and the engine at HEAD.

| row | verdict | evidence |
|:--|:--|:--|
| 18-WHOLE-ROW-CHARGE-0CXE2G04878RY9AA | STALE | `477b2342` refuted in Google, 2 arms, 15 documents |
| 18-WHOLE-ROW-CHARGE-MEASURED-EIGHT-IMPROVED | STALE | `6e8f6efa` corpus pass 243/243: fixes 8, regresses 6, gate REFUSED |
| 18-WHOLE-ROW-CHARGE-PATCH-VERIFIED | STALE | same corpus pass; `7d91522d` refuted every discriminator |
| 59-SHAPE-ANCHOR-BOX-IN-PLACE | STALE | `bac73372` measured in Google, reverted, worth 0 documents |
| ROW-RUNG-ONE-BUCKET-GATE | STALE | `f75bb048` gate fires on 0 of 365 rows; `e7d4b60c` pins the regression to `8fb4f503` |
| TXT-COLUMN-GUARD-G545-FOUND | LANDED | `627669db`; HEAD `TxtWriter.java:957-959` |
| TXT-COLUMN-PROSE-GUARD | LANDED | `627669db`; `TxtWriter.java:1029` `rightIsProse` |
| TXT-DOCX-TICKS-MEASURED | LANDED | `53cf3289`; `DocxWriter.java:4818` `tickMarks`, refined by `8b85bf6b` |
| TXT-T16-MODAL-EDGE-IS-INDENTED-PROSE | **GENUINELY UNLANDED** | landed in `6fc99307`, then removed as a side effect of `74c75c8d` (an unrelated gverify time-budget commit). Patch in the tree: `FINDINGS/TXT-T16-MODAL-EDGE-PROSE-06DEC-agent.patch`, applies clean |

The t16 row is not inert: `STRUCTURE-LAST.json` records **t16_columns failing 7 documents**. It needs a
full 244 `.txt` re-measure before the gate will take it, which is why it is still open.

The three whole-row-charge rows keep reappearing because none of them was closed in `ATTEMPTS.json`.
