# txtA-25 - the .txt leg: 240 of 244 clean, 4 failing, four distinct root causes

25 Dec 2026, sub-agent 2 of 2 this run (read-only; no edits, no builds, no conversions).

Numbers from `tools/p2w-bench/txt/RANKING-TXT.csv` and `tools/p2w-bench/txt/STATE-TXT.json`
(scored 244, clean 240, failing 4). **`tools/p2w-bench/RANKING-TXT.csv` is STALE** - its own README
says so, 213 rows / 64 failing; the live store is `tools/p2w-bench/txt/`.
`STRUCTURE-LAST.json` (`fail: 25`) is a separate instrument (t15-t18), not the clean count.

| document | failing check | candidate fix | pending / gate |
|---|---|---|---|
| `eq-inline-01` | `t01_word_accuracy` (8/9) | named - superscript runs detached in the row-mate claim loop; 3 attempts reverted | no pending row (3/3 skipped) |
| `legal-pleading-us-02` | `t08_line_order` (17 vs 18 pairs) | named but advised against - `blocksInReadOrder` column-band reorder, a 3.3 pt tie | `txt:legal-pleading-us-02` 0/3 - **deferred**, not in GATE-SNAPSHOT |
| `script-telugu-03` | `t12_word_invention` (1 char) | the .txt is right; `verify_txt` census is one char short (`/ActualText`) | `txt:script-telugu-03` 0/3 - **deferred** |
| `Prakashan_Print_Fidelity_Handbook` | `t01_word_accuracy` + `t12_word_invention` | NONE - own class (multi-sheet handbook), 3 attempts reverted | no pending row (3/3 skipped) |

No single shared class: four distinct root causes. GATE-SNAPSHOT.json contains no `txt:` id.
