# P2W Fixer - Run Report

**28 Dec 2026 · slot 23:00 → 23:41 IST · 40 min**

## Stage and the two refusal counts that decide it

**STAGE C.** `gverify.py --report`, at the start and at the end of the run: **Google refused 0 of
244, LibreOffice refused 0 of 244** (page count). `snapshot.py`: **68 frozen, 0 still open - the
snapshot is CLEAR**, so the gate is open for new document work.

Google clean **30** of 244, LibreOffice clean **77** of 244 - both unchanged at the end of the run,
because the one arm this run measured was reverted and the tree is back on HEAD's engine
`d18f7d0f42813e8d`.

The .txt half is its own gate: 244 scored, 242 clean, 2 failing (`t01_word_accuracy` on 2).

## The class this run took, and why

`classpick.py` printed the ceiling: 30 of 244 clean now, 38 of 244 ceiling, and said the only thing
that can raise it is reopening the skipped class **18_displacement**, which owns **206 of 244
documents**. Every other class is capped at 38 while it is skipped. So this run reopened it
(`skip.py --reset 18_displacement`) and took the arm the previous run named as next.

## Attempt - arm15 as a paragraph-level w:pBdr in the engine. REVERTED.

**The change** (`DocxWriter.java`, the table writer): where the table's `w:tblBorders/w:insideH` is
drawn, every cell's last paragraph in every row but the last gets
`<w:pBdr><w:bottom w:val="single" w:sz="4" w:space="0" w:color="9B9B9B"/></w:pBdr>` (after
`w:pStyle` in the cell's `w:pPr`, in both the single-paragraph cell path and `cellParaXml`).
`insideH` is left drawn: attempt 46 had measured the `w:tcBorders` form inert on all 82 documents,
and a sub-agent this run measured that the `59_shape_anchor` loss on `402_calendar_month_grid`
comes from deleting `insideH`, not from the border itself.

Built engine `db44bafbbeaece29`; corpus 244/244 reconverted; **88 of 244 word/document.xml moved**;
**all 88 measured in Google** (release `p2w-att47-28dec`, suffix `att47p`, 8 gcheck chunks, 0
refused) and in LibreOffice by the same gcheck leg.

| | HEAD `d18f7d0f42813e8d` | arm `db44bafbbeaece29` |
|---|---:|---:|
| Google clean, the 88 moved documents | 0 | **3** |
| Google clean, whole corpus | 30 of 244 | **33 of 244** |
| documents gaining a check (Google) | - | 4 |
| documents losing a check (Google) | - | **5** |
| `18_displacement` cleared | - | 3 of 88 |
| LibreOffice, the same 88 | - | 2 gains, **10 losses** |

Gains in Google: `324_loan_amortisation_schedule` (cleared 18_displacement, 23_line_pitch,
25_invisible_text, 44_header_footer - clean), `76_devanagari_table` (18_displacement, 23_line_pitch
- clean), `script-devanagari-heavy-08` (6 checks - clean), `script-gujarati-04` (25_invisible_text).
Losses in Google: `402_calendar_month_grid` and `purchase-order` newly fail `59_shape_anchor`;
`40_devanagari_shaping_font`, `boq-tender-bill-of-quantities`, `table-with-merged-cells` newly fail
`23_line_pitch`. In LibreOffice the same 88 lose 10 checks (59_shape_anchor on 6, 46_text_crossing_rule on 4).

`regress.py --check`: **REFUSED - 5 document(s) newly fail Google check(s) the committed verdict
passed.** The engine change was reverted, the corpus reconverted on `d18f7d0f42813e8d`, both
measurement stores restored to HEAD, and the finding committed
(`FINDINGS/28DEC-18-DISPLACEMENT-ATT47-PBDR-IN-THE-ENGINE-3-CLEAN-GAINED-5-GOOGLE-10-LO-CHECKS-LOST-REVERTED-28DEC-fixer.md`).
No construct narrows it: the 4 gain documents and the 5 loss documents overlap on every property
the .docx carries (anchors 0-1483 both sides, tables 1-6, rows 6-246, footer part on both, post-arm
pBdr count 12-1440 both).

## Rows closed

None. No patch was in hand that could land, so nothing was committed as an engine change and no
row was closed. 18_displacement stands at 48 attempts of 10, SKIPPED again; the frozen snapshot was
already CLEAR and stays CLEAR.

## Sub-agents - two, and what each changed

1. `59_shape_anchor` risk construct - refuted a predicate; reproduced the 402 loss from live Google
   renders and found the cause (deleting insideH merges the six per-row rule faces into one, the
   anchor box then coincides with the source band). That is why this run kept insideH drawn. It
   predicted 12 of the 56 exposed documents would lose 59_shape_anchor; 2 did.
2. FOOTERGAP skip construct - the ratio predicate exists (pinned/grow 25.5% for
   table-with-no-header-row vs 57-86% for the four landed wins) but is not landable: a skip routes
   the page into the AUTOPAGE rewrite that emits w:before-any, and a 1/3 threshold flips 5
   documents, not 1. So the footer half of arm15 stays unlanded.

## Clean count

| | |
|---|---:|
| **Documents clean in Google (every applicable check)** | **30** |
| **Clean - every check offered, derived by truthnow.py** | **30** of 244 |
| Engine the count describes | d18f7d0f42813e8d |
| Age of that measurement | 245 min |
| Clean across **all** engines | **30** of 244 - the tree-engine number above plus 0 row(s) still carrying an older engine |
| **Documents clean in LibreOffice** | **77** on the engine in the tree, **77** across all engines, 0 refused |
| Why this line exists | a probe that refutes a patch is measurement, not progress - this is the number that says whether a document became usable |
| **1 check from clean** | **53** documents - one class fix finishes each outright |
| 2 checks from clean | 51 documents |
| 3 or more | 110 documents |

## The txt

| | |
|:--|:--|
| Measured | **2026-12-28 21:23** |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **242** (99.2%) |
| Failing at least one check | **2** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 2 documents |

## Subagents

| Agent | Sent to find | Deployed | Landed | Took |
|:--|:--|--:|--:|--:|
| `18_dA-04` | why the paragraph-level w:pBdr arm loses 59_shape_an | 23:39 | - | - |
| `18_dB-04` | what the 18_displacement failure consists of across  | 23:39 | - | - |

## Timing

| | |
|:--|:--|
| Slot window | 23:00 → 23:41 · 40 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 59 |
| Longest silence | **27.8 min** — from 23:05:12, after `pending.py: reading the pending gate` |
| Silences over 2 min | 3 |
| Time with no tool call | **32 min of 40 = 81%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **6 min** | `####` |
| fix - diagnose and change the engine | **27 min** | `################` |
| record - attempt, handoff, class rows | **2 min** | `#` |
| other - not attributed to a tool | **1 min** | `#` |

The unattributed row is 3 distinct beat(s) that matched no phase. They said:

- `18_displacement -> reverted`
- `attempt 47 reverted, committing the record`
- `fixer released`

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 23:33 | **reverted** | 0/244 | attempt 47: arm15 in the ENGINE as a paragraph-level w:pBdr/w:bottom on each cell's last paragraph, every row but the last, with tblBorders/insideH set to nil - SCOPED by row slack (applied only where a majority of rows hold their measured cell baseline within 20 pt of the row's bottom rule; 402_cal |
| 23:46 | **reverted** | 4/244 | attempt 48 (same run as the unscoped arm; the ledger's attempt 47 was the row-slack-scoped arm from the 23:00 slot): arm15 as paragraph-level w:pBdr/w:bottom (sz 4, 9B9B9B, space 0) on every cell's last paragraph, every row but the last, wherever tblBorders/insideH is drawn, insideH LEFT DRAWN (atte |

## What remains

18_displacement is the whole of the remaining ceiling (38 -> 243 needs it). The unscoped pBdr arm
does clear 18_displacement on 3 documents and makes them clean, so the construct is right; the cost
is 5 Google checks and 10 LO checks. A narrowing that separates those from the gains is the next
question. Stage C is otherwise open: snapshot CLEAR, refusals 0 on both renderers.

## Note on the slot

A second fixer run took the slot at 23:00 IST while this one was measuring, recorded its own
attempt 47 (the row-slack-scoped pBdr arm, reverted) and released the slot at 23:41 IST; the
report.py header above is that slot's window. This run's finding and attempt record were rebased
onto it and pushed after it (commits 46e16e5fe, 9703fda63).
