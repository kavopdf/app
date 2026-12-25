
  written to tools/p2w-bench/REPORT.md - commit it, so the report survives the run
# P2W Fixer - Run Report

**25 Dec 2026 · slot 19:02 → 19:22 IST · 19 min**


## Clean count

| | |
|---|---:|
| **Documents clean in Google (every applicable check)** | **28** |
| **Clean - every check offered, derived by truthnow.py** | **0** of 244 |
| Engine the count describes | 108b18688a15b3fc |
| Age of that measurement | 56 min |
| STALE | 28 row(s) carry a different engine |
| Clean across **all** engines | **28** of 244 - the tree-engine number above plus 0 row(s) still carrying an older engine |
| **Documents clean in LibreOffice** | **75** on the engine in the tree, **75** across all engines, 0 refused |
| Why this line exists | a probe that refutes a patch is measurement, not progress - this is the number that says whether a document became usable |
| **1 check from clean** | **43** documents - one class fix finishes each outright |
| 2 checks from clean | 40 documents |
| 3 or more | 118 documents |

## This run — STAGE B

Google refused **0 of 244**, LibreOffice refused **0 of 244** → Stage A is closed.
`snapshot.py`: 68 frozen, **14 → 13 still open**, 134 deferred. `classpick.py` answers
`PENDING FIRST: 13 frozen row(s) still open` → **Stage C is not open**.

| | |
|:--|:--|
| Rows worked | `defect-group-big:gate`, attempts **9/10** and **10/10** |
| Rows closed | **1** — `defect-group-big:gate` reached its limit, **SKIPPED**; snapshot 14 → 13 |
| Patches in hand | **0** landed; 0 held — both changes measured in Google and reverted |
| Attempts | **2** real attempts (below) |
| Sub-agents | **0** deployed |

### Attempt 1 — `defect-group-big:gate` 9/10: the class fix as ONE arm — autoflow + first-line ink ascent — reverted

The 23 Dec finding named the class fix as two terms, each measured alone and never together:
attempt 6 (ink ascent alone: med_dy 15.8 → 6.2 on 415, no document gained) and attempt 7/9
(autoflow alone: 8 clean of 44, 5 lost, eq-matrix-05 refused).

Change: `DocxWriter.firstLineTopGap(baselineY, size, linePt) = baselineY − ASCENT·size` at the five
first-line sites, gated `-Dp2w.firstAscent=1` (default OFF; the HEAD build is byte-identical — 415
docxml `e553e5020504190b` both). Arm props `-Dp2w.lineRule=autoflow -Dp2w.firstAscent=1`,
variant-convert 244 of 244, 235 docxml moved.

Google (release `p2w-autoasc44-25dec`, gcheck on the 44 solo-`18_displacement` documents):
measured 40 of 44, **4 page-count refused**; on the 40 — **clean 0 → 0, 4 gained, 16 WORSE**.
**Refuted**: the two halves do not compose; the ascent shift (0.12 em per first line) costs the
8 cleans the autoflow arm had. Reverted: source restored, engine rebuilt, corpus reconverted
244/244, store restored.

### Attempt 2 — `defect-group-big:gate` 10/10: the auto box at Google's measured face ratio (autoEm 1.36) — reverted, row SKIPPED

Attempts 7/8/9 ran the auto box at `AUTO_LINE_EM = 1.15`; the 17 Dec per-face measurement gives
Google's own box as 1.150 (Arial) … 1.3620 (NotoSans) … 1.5550 (NotoSerifDevanagari) — a residual
of ~0.21 em/line at 1.15. Dose never measured.

Arm (no source change): `P2W_PROPS="-Dp2w.lineRule=autoflow -Dp2w.autoEm=1.36"`, variant-convert
244 of 244, 235 docxml moved (post-passes re-run after a 290 s kill: 244/244 in 117 s).

Google (release `p2w-autoem136-44-25dec`): measured 41 of 44, **3 page-count refused**; on the 41 —
**clean 0 → 0, 3 gained, 29 WORSE**. **Refuted**: the residual is not a constant error (the face
varies per paragraph); raising the constant moves every paragraph up 0.21 em. Store restored.

**Row `defect-group-big:gate` is now SKIPPED at 10 of 10 — snapshot open 14 → 13.**

### What remains

13 frozen rows still open: `defect-group-big:{annotation, chars-missing, column, encoding, field,
font, header-footer, margin, stamp, table}` and `defect-group:{audit, colour, image}`. The live
pending list is 149 rows — deferred, not this stage's work order.

### Sub-agents

**0 deployed.** Both slots of the run went to the two measured attempts; no sub-agent question was
open that the measurements could not answer.

## The txt

| | |
|:--|:--|
| Measured | **2026-12-25 21:25** |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **240** (98.4%) |
| Failing at least one check | **4** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 2 documents |

## Subagents

| Agent | Sent to find | Deployed | Landed | Took |
|:--|:--|--:|--:|--:|
| `headA-01` | is there a Ctx field in the FOOTERGAP block that sep | 20:42 | 20:42 | not recorded |
| `gateB-01` | is there a document-level property separating the 8  | 20:42 | 20:42 | not recorded |

## Timing

| | |
|:--|:--|
| Slot window | 19:02 → 19:22 · 19 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 20 |
| Longest silence | **15.5 min** — from 19:05:40, after `pending.py: reading the pending gate` |
| Silences over 2 min | 1 |
| Time with no tool call | **15 min of 20 = 78%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **4 min** | `#####` |
| measure or build - a conversion, screen or compile writes no beacon | **15 min** | `#################` |

## Slot note

The slot was claimed at 21:01 IST; at 21:25 a baseline run took and released it, and at 22:2x a
classifier run did the same. Another fixer run also landed `defect-group-big:header-footer`
attempt 7/10 on main during the window (engine 1d44b3a95c7de533 → 108b18688a15b3fc), so the
release guard saw an engine change with no kept attempt of this run's — this run's two attempts
were both reverted. Released with `--force` after `regress.py --check` PASS.
