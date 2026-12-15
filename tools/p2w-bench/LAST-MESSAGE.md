# P2W fixer - 15 Dec 2026, slot 06:02 -> running IST · 50 min

**Stage A. Nothing else may run: Google refused 14 and LibreOffice refused 6, and both must read 0 before a
different kind of row may be taken. Google is primary; a change that clears LibreOffice and adds Google is
not a fix, which is exactly what this run measured and refused.**

## The two numbers that decide the stage

| | Google | LibreOffice |
|---|---:|---:|
| pass every check offered | **13** | **11** |
| refused (page count) | **14 of 244** | **6 of 244** |

Out of the 244-document corpus, 230 carry a pair of measurements and both halves sit on the engine in the
tree, `1f222952ba07cfbe` (244 of 244 each). From `gverify.py --report` and `gverify.py --matrix`.

## What this run did

One `page-count` row: the floored-line unit fix, narrowed to 6 documents, which the 15 Dec brief named as
the next arm. Built, converted all 244, measured on BOTH renderers, compared against HEAD.

| | LibreOffice | Google |
|---|---|---|
| before the arm | 6 refused | 14 refused |
| after the arm | **3 refused** | **20 refused** |
| verdict | 3 cleared | 6 NEW refusals |

The six documents it touches all became Google page-count refusals. Google is primary. Refused, engine
reverted, tree carries no change from it.

**Why, and it is structural rather than a tuning problem.** Measured on the pod at 11 pt:
`w:line="13" auto` gives LibreOffice 7.50 pt (it clamps a proportional spacing to a fixed half-line) and
Google 0.65 pt; `w:line="13" exact` gives LibreOffice 0.65 pt and Google 12.98 pt (Google ignores exact).
There is no third value, so every variant of this arm is a choice of which renderer to break. The next arm
is named in the brief: reader-side fragment merge, where the fragment stops being its own paragraph.

## Patches in hand, and which landed

| | |
|---|---|
| the floored-line unit arm (narrowed, 6 documents) | built, measured on both legs, **refused on the Google leg**, reverted - the tree carries no engine change |
| two audits committed | the 6 LibreOffice refusals with the construct and file:line for each; the 15 Google refusals with the engine's judged height against Google's measured last-ink y in twips |
| one pipeline fix landed | `round.py --heartbeat` committed the whole index, so a run's staged work landed under a beacon message past the gate; it now names its pathspec. Verified by staging work and beating. |

## Rows and attempts

| | |
|---|---|
| rows closed | **0** - the three `page-count-lo` rows are held open |
| attempts recorded | **3**, on `page-count-lo:78_mixed_english_devanagari_line` (3/3), `page-count-lo:legal-indian-court-03` (2/3), `page-count-lo:script-tamil-01` (2/3) |
| what those attempts measured | one arm, both renderers, two engines, 24 Google uploads, 6 distinct docx sha256 per arm per engine |

## What remains

| | |
|---|---|
| Google refused | **14** documents |
| LibreOffice refused | **6** documents |
| pending rows | **232**, of which **0** need a decision |
| stage | **A**, until both refusal counts read 0 |

## The txt

| | |
|:--|:--|
| Measured | **5.5 h ago** |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **233** (95.5%) |
| Failing at least one check | **11** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 6 documents |

## Timing

| | |
|:--|:--|
| Slot window | 06:02 → running · 50 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 80 |
| Longest silence | **22.6 min** — from 06:02:59, after `pending.py: reading the pending gate` |
| Silences over 2 min | 4 |
| Time with no tool call | **43 min of 49 = 89%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **8 min** | `####` |
| build - compiling the engine | **3 min** | `#` |
| fix - diagnose and change the engine | **21 min** | `##########` |
| measure or build - a conversion, screen or compile writes no beacon | **16 min** | `#######` |
| other - not attributed to a tool | **0 min** | `#` |

The unattributed row is 4 distinct beat(s) that matched no phase. They said:

- `fixer released (forced)`
- `heartbeat from a run that does not hold fixer: classify stage: lo-stale check + matrix table`
- `classifier released`
