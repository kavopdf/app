# P2W Fixer - Run Report

**16 Dec 2026 · slot 08:03 → 08:57 IST · 54 min**

**STAGE A. Google refused 9 of 244, LibreOffice refused 0 of 244** - the pair that decides the stage.
Both read live off `gverify.py --report` on `7cef7b3b4a2da27c`, 244 of 244 rows measured on the
engine in the tree. The pending list and every new class wait behind it.

**The two clean counts, side by side.** Google: **13** documents pass every check offered.
LibreOffice: **68** of the 235 pairs pass every check offered. Google is primary and it is the 13.
The .txt gate reads **233 clean, 11 failing** of 244.

**Two runs shared this slot and that is a defect, recorded in BLOCKERS.md.** The 08:03 claim never
beat - `fixer_last_beat` read 07:01, 80 minutes old against a 45-minute `CLAIM_STALE_MIN` - so it was
force-released at 08:22 and claimed again. The 08:03 run was in fact alive and pushing the whole time;
origin received its gate change and its report at 08:40-08:42. Both lines of work are on main
(`b8ae0bf2b`), the engine is unchanged by either, and `regress.py --check` reads PASS.

**One patch in hand, not landed.** The line-box re-parameterisation: move the difference between the
declared exact line box and Google's own line height out of `w:before` and into `w:line`. Gated and
OFF as `-Dp2w.lineBox=1`; the property is not in the tree.

Measured on Drive through `gpage-local.py`, HEAD control uploaded in the same session:

| document | source | HEAD control | arm | verdict |
|---|---:|---:|---:|---|
| `script-devanagari-heavy-08` | 1 | **2** | **1** | **CLEARED** |
| `price-list-right-aligned-amounts` | 1 | store: 2 | **1** | **CLEARED** |
| `itr-computation-with-slab-table` | 1 | store: 2 | 2 | not cleared |

Two of three, on the primary renderer. Byte audit, all 244: `word/document.xml` changes on **112**
and is identical on 132. Pixel leg, `screen.py --docs` on six of the changed: **6 same, 0 better,
0 worse** - and that screen is now known to be too small (next paragraph).

**The arm's rationale was refuted by an audit in the same run, and the finding is corrected.** An
independent sub-agent showed the baseline law is `LINE_BASE * box` (0.8), not `line - descent`, and
that `DocxWriter.java:9769-9775` already measured this exact transform at the row level and rejected
it - "writing `before = rowLineTw - box` … moved every cell 0.2 * row pitch lower and 18_median_dy
went 64 -> 100 documents". So the change is **not** layout-neutral by construction. The two Google
page counts above survive; the claim that predicted them does not. The corpus pass decides the arm.

**Rows closed: 0. Attempts: 3.** Attempt 77 on `00_page_count`, outcome `reverted`, 0 of 9 moved.
Two further arms refuted inside it with numbers, not prose: `-Dp2w.autoSlackTw=4000` fires on none of
the nine refusals on this engine, and the judged-height gate is dead in both directions -
`eq-matrix-05` refused 3829 twips under budget, `62_two_col_newsletter_pull_quote` clean 6360 over it.

**Two agents deployed**, both recorded: a ranked map of the eight untried arms against the nine
(`FINDINGS/UNTRIED-ARMS-VS-THE-NINE-REFUSALS-16DEC-agent.md` - A1 anchor-only carriers for
`eq-matrix-05`, 531 pt deficit over 35 one-twip carriers, and A2 the absolute-gap cap for
`330_cad_drawing_sheet`, measured dose 1900 twips, are the only two that could clear a NEW document;
`itr-computation-with-slab-table` has no reachable arm), and the audit above
(`FINDINGS/AUDIT-LINE-BOX-REPARAMETERISATION-16DEC-agent.md`).

**What remains: 9 Google refusals, 0 LibreOffice refusals.** The arm that clears two of them is
measured and on record; it needs the ~43-minute `score-slice.py` corpus pass on 112 documents before
it can land, and the audit says that pass is now the question rather than a formality.

## The txt

| | |
|:--|:--|
| Measured | **11.2 h ago** - nothing re-measures this on a schedule; run `txt_gate.py --score 60` |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **233** (95.5%) |
| Failing at least one check | **11** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 6 documents |

## Timing

| | |
|:--|:--|
| Slot window | 08:03 → 08:57 · 54 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 137 |
| Longest silence | **11.4 min** — from 08:03:30, after `pending.py: reading the pending gate` |
| Silences over 2 min | 7 |
| Time with no tool call | **38 min of 54 = 71%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **6 min** | `###` |
| build - compiling the engine | **13 min** | `######` |
| fix - diagnose and change the engine | **2 min** | `#` |
| measure or build - a conversion, screen or compile writes no beacon | **26 min** | `###########` |
| other - not attributed to a tool | **4 min** | `##` |

The unattributed row is 4 distinct beat(s) that matched no phase. They said:

- `diagnosed 041122: engine pitch 240tw vs source 10.8pt; measuring arm`
- `fixer released (forced)`
- `00_page_count -> reverted`
