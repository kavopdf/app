# P2W Fixer - 06 Dec 2026 · slot 17:17 → running IST

**Queue #1 and #3 were already landed by the previous slot - I verified that by measurement, then
spent this slot on the structure queue: `t17_token_split`. Two attempts, the second kept.**

## What I did, in order

1. **Fresh clone, gate armed, corpus built.** 244 of 244 PDFs converted on engine `ebbffd9f8191d9ca`,
   stamp written, `regress.py --check` **PASS**. (Two 300 s calls went to `install-gate.sh` /
   `corpus-slice.py`; the slices resume, so nothing was lost.)
2. **Queue #1, the column fix: already landed** - nothing to apply, `FINDINGS/TXT-COLUMN-REORDER-FIXED-05DEC-agent.patch`
   is superseded by the tree.
3. **Queue #3, the drawn marks: already landed** - `391_survey_questionnaire_grid.txt` carries its eight
   X glyphs.
4. **Attempt 1 on `t17_token_split` - the wrap.** Changed `TxtWriter.appendTable` (line 1536) to break
   at the last space inside the page window instead of chopping every `maxCol` characters. Compiled,
   converted 10 documents (the 6 failing + 4 controls). **Byte-identical `.txt` on all 10**
   (1128c/27L, 2464c/43L, 2268c/27L unchanged). The bare-delimiter lines are page content, not wrap
   output. Reverted.
5. **Attempt 2 on `t17_token_split` - the check was wrong. KEPT.** v3 counts any delimiter-only line as
   a cut token and justified it with "no page draws a line whose only content is a slash". Measured
   false for dashes: `392_statistical_console_output` draws `---` **alone at y=227.0, 1 word**, and
   `71_invoice_space_aligned_no_rules` draws `----…----` **alone at y=165.0 and y=360.0**. v4 passes a
   bare-delimiter line when the page draws that string on a baseline of its own. Committed `05cf7c33`.

## Numbers

| | |
|---|---:|
| Queue item worked | `t17_token_split` (txt structure) |
| Attempts made | **2** (both on `t17_token_split`: wrap, then check) |
| Rows closed | 0 - the row stays open on its 3 real documents |
| Rows skipped | 0 new |
| Documents removed from a failing set | **2** (`392_statistical_console_output`, `71_invoice_space_aligned_no_rules`) |
| Documents newly failing | **0** (set difference against the 33-name v3 list) |
| Structure count (`STRUCTURE-LAST.json`) | **31 of 244** (was 33) |
| - `t15_page_width` / `t16_columns` / `t17_token_split` / `t18_structure` | 22 / 7 / **3** / 2 |
| Pending work rows remaining | 48 |
| Regression gate | `regress.py --check` **PASS**, scope `txt` |
| Corpus converted | 244 of 244 |

### Per-document share5 against `RANKING-BASELINE.csv` (unchanged this slot - no .docx work)

| | |
|---|---:|
| Measured pairs | **243** (244 documents; `416_many_tiny_pages` unmeasured on both sides) |
| Worse than 15 Nov | **84** |
| Better than 15 Nov | **56** |
| Unchanged at 2dp | **103** |
| Mean share5 | **6.7140 -> 7.6515 (+13.96%)** |

Worst three: `table-with-no-header-row` **+45.97**, `boq-tender-bill-of-quantities` **+34.38**,
`very-long-single-column-table` **+31.97**. I moved none of them; this slot did no .docx work.

## What the two attempts proved

- The `appendTable` wrap is **not** where a bare-delimiter line comes from. Anyone attempting t17 again
  should not start there; start from the three documents' own page geometry.
- `t17`'s remaining 3 documents are real: `77_arabic_rtl_document` (the `/` shares a baseline with
  `رقم الفاتورة : 2025 0884 ME/INV/`), `78_mixed_english_devanagari_line` (`:` twice, no such baseline),
  `script-mixed-indian-07` (`-` and `/`, no such baseline). One attempt of three is still available.

## Next run

`t17_token_split` attempt 3 must be the root cause for those three: the Arabic case is a right-to-left
reordering inside one baseline, not a wrap. `t15_page_width` (22 documents) is the largest block and
remains skipped with three refutations on record - it needs a fresh cycle, not a fourth local fix.

## The txt

| | |
|:--|:--|
| Measured | **7.1 h ago** - nothing re-measures this on a schedule; run `txt_gate.py --score 60` |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **224** (91.8%) |
| Failing at least one check | **20** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 15 documents |

## Timing

| | |
|:--|:--|
| Slot window | 17:17 → running · 23 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 32 |
| Longest silence | **6.6 min** — from 17:33:33, after `lastmessage.py: checking a tool's output` |
| Silences over 2 min | 3 |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **9 min** | `##############` |
| build - compiling the engine | **3 min** | `#####` |
| measure or build - a conversion, screen or compile writes no beacon | **1 min** | `##` |
