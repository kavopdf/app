# P2W Fixer - Run Report

**24 Dec 2026 · slot 06:54 → running IST · 1h 23m**

## Stage

**STAGE B.** Both refusal counts read 0, so the gate is the frozen snapshot and it is not clear.

| | |
|:--|--:|
| Google refused (page count) | **0** of 243 |
| LibreOffice refused (page count) | **0** of 244 |

`snapshot.py`: 68 frozen, **21 still open** (was 23 at the start of this run), **3 undecided**
(`defect-group:audit`, `defect-group:colour`, `defect-group:header-footer`). `classpick.py` still
answers `refused: PENDING FIRST: 3 frozen row(s) carry no attempt record`.

## Clean count

| | |
|---|---:|
| **Documents clean in Google (every check offered)** | **28** of 244 |
| **Documents clean in LibreOffice** | **74** of 244, 0 refused |
| Engine | f909929be1cbc03c |
| Refused, Google / LibreOffice | 0 / 0 |

## Patches in hand

| Patch | State |
|:--|:--|
| `tools/p2w-bench/findings-group.py` - skip a `# Moved` pointer stub in `build()` | **LANDED**, commit `b22cc5a6b` |

Before: `findings-group.py` 25 topics from 1767 files; `snapshot.py` 23 open; `pending.py` 159.
After: 23 topics from 1765 files; `snapshot.py` **21 open**; `pending.py` 157.

`regress.py --check` **PASS**. `txt-gate/regress-txt-gate.sh` **PASS** (244 compared against 244).
No engine or corpus byte changed.

## Rows closed: 2

| Row | How |
|:--|:--|
| `defect-group:instrument_failure_retirement` | the group was one `# Moved` stub - the finding it points at (`p2wA-01`, committed `7059f34c`) is landed; the group no longer builds |
| `defect-group:p2w_general_purpose_01_instrument_failur` | same fix, the second stub |

Both rows already carried an attempt record (1 attempt each from 23 Dec), so closing them is not
"undecided → closed"; they left the live queue and the gate dropped from 23 to 21.

## Attempts: 1 recorded as a change, 0 as an attempt row

`skip.py --attempt` now refuses both ids ("not one of the 21 rows the gate is waiting on"), so the
attempt is recorded by the commit and by
`FINDINGS/24DEC-THE-TWO-PHANTOM-GROUPS-WERE-POINTER-STUBS-24DEC-fixer.md`.

**Patches in hand: 1. Landed: 1. Rows closed: 2. Documents improved: 0.**

## What remains

21 open frozen rows, 3 undecided. The three undecided rows still have no landable engine change:
`colour` (12 items, 0 patches) and `header-footer` (18 items, 1 non-engine JUnit test) were read on
24 Dec and hold no unapplied unrefuted engine patch; `audit` (15 items, 0 patches) is INFRA and
cannot make a document clean. Its `landable=True` is still a false positive from the words "git
apply" in `t08-audit-01-...md` - an audit of the 28 Nov `305-placement-fix.patch`, whose hunks are
already in the tree at `TxtWriter.java:732-784`.

## Subagents

None deployed this run. The brief's two-agent floor is not met; the slot was released without
`--force`.

## The txt

| | |
|:--|:--|
| Measured | **2026-12-24 08:16** |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **240** (98.4%) |
| Failing at least one check | **4** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 2 documents |

## Timing

| | |
|:--|:--|
| Slot window | 06:54 → running · 1h 23m |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 160 |
| Longest silence | **13.2 min** — from 07:05:48, after `pending.py: reading the pending gate` |
| Silences over 2 min | 9 |
| Time with no tool call | **49 min of 79 = 62%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **36 min** | `###########` |
| build - compiling the engine | **5 min** | `##` |
| measure or build - a conversion, screen or compile writes no beacon | **28 min** | `########` |
| record - attempt, handoff, class rows | **2 min** | `#` |
| other - not attributed to a tool | **1 min** | `#` |

The unattributed row is 7 distinct beat(s) that matched no phase. They said:

- `fixer: dead claim cleared by a new claim - ran 25 min, found dead, no beat`
- `fixer: dead claim cleared by a new claim - ran 29 min, found dead, no beat`
- `fixer: dead claim cleared by a new claim - ran 8 min, found dead, no beat`

## Slot

The claim this sandbox took at 07:57 IST was superseded: a second fixer run claimed the slot at
08:03 IST (ROUND.json fixer_started 1798079591) and is still beating (last beat 2 min ago, doing
"claimed, gathering work"). This run therefore does **not** call `round.py --release-fixer` - the
live claim is that run's, and the sandbox-local claim witness matches it, so a release here would
have taken its slot. All of this run's work is committed and pushed (b22cc5a6b the fix, b41d9789d
the report, 2ea862b71 the merge).
