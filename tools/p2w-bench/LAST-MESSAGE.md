# FIXER REPORT - 24 DEC, slot 23:01 -> running IST

## STAGE: B - the frozen rows

    Google refused (page count)    0 refused (241 records verified)
    LibreOffice refused            0 of 244
    frozen snapshot open           19 at claim -> 21 at release (1 closed by this run: open:401_trifold_brochure; 3 frozen regression rows re-keyed into the live queue by another run)

Stage A is clear on both renderers, so the gate is the snapshot, not the live list. `classpick.py`
still answers PENDING FIRST (18 frozen rows open). Stage C is not open.

## THE NUMBERS, READ FROM THE TOOLS AT REPORT TIME

    Google clean (primary)          28 of 244 verified   (28 measured on this engine, 0 carried)
    LibreOffice clean (secondary)   75 of 244
    .txt                            unchanged this run
    Google refused (page count)     0 refused (241 records verified)
    LibreOffice refused (page count) 0 of 244

Note on the denominator: `gverify.py --report` read 244 verified at claim and reads 241 now, out of the 244-document corpus. Three
records are queued for re-measure after this run's engine rebuild (the known non-reproducible
`word/document.xml` pair the 17 Dec note names - `Prakashan_Print_Fidelity_Handbook` and
`eq-matrix-05` - plus one more). No document became refused; the clean count did not move.

## PATCHES IN HAND

1. **LANDED - `tools/p2w-bench/round.py`: a run that re-enters its own claim must not read its own
   beacon as a busy rival.** Measured at the start of this run: `--claim-fixer` wrote the claim
   locally and the call was killed by the sandbox timeout before the push landed; `--heartbeat` then
   pushed a beat for the slot this sandbox held, and the next `--claim-fixer` answered "fixer busy -
   last activity 1 min ago (stale after 45 min)" on its own claim, its own beacon, its own marker.
   `_own` (the sandbox-local marker) was computed and never consulted by the busy test. After the
   fix: `fixer claimed at 23:05 (on origin)`, exit 0. A rival claim or rival beat live on origin
   still wins. Commit 15c0e49f0. `selfcheck.py --save` exit 0 - nothing that was fine is broken.
2. **NOT LANDED - `patches/24DEC-linebox-natural-attempt3-401-trifold.patch`**: `-Dp2w.lineBox=natural`
   for `open:401_trifold_brochure`. Measured on the one document, both renderers, same build:
   Google 35/42 -> 36/42 (`23_line_pitch` cleared, `18_displacement` med_dy 74.9 -> 15.0 pt, worst
   99.4 -> 16.0), LibreOffice 41/42 unchanged. The gate refuses it as an unmeasured engine change
   (`regress.py --check`: 242 of 244 Google results carry the engine in the tree), and 244 Google
   renders do not fit this slot. The engine is reverted to HEAD and rebuilt; the patch and the
   finding are committed.

## ROWS CLOSED

    open:401_trifold_brochure      attempt 3 of 3 -> SKIPPED, row closed
    frozen snapshot                19 open at claim -> 21 at release (this run closed 1; 3 regression rows re-keyed in)

## ATTEMPTS

    open:401_trifold_brochure  attempt 3/3, outcome reverted, google 1, total 1

Four arms measured in one build on the same document: correction added on every flow paragraph
(LO 39/42, refuted); correction subtracted on every flow paragraph (Google 38/42, med_dy 8.8, but LO
40/42 - refuted, LO loses `59_shape_anchor`); correction subtracted on page-first only (Google
36/42, LO 41/42 - the form kept); no correction (36/42, LO 41/42 - same). The sign is what attempts
2 and 3 of this row (23 Dec) got wrong; that is what this attempt proved.

## WHAT REMAINS

- 21 frozen Stage-B rows open: 12 `defect-group-big:*`, 6 `defect-group:*`. Nearest the limit:
  `defect-group-big:text-position` 8/10, `defect-group-big:ledger` 7/10.
- The lineBox=natural patch needs a full-corpus measurement (convert, restamp, LO stale, Google leg
  for the moved documents) before it can land.
- Stage C (new document fixing, 243 of 244 on Google, LO and .txt) stays closed until the snapshot
  is clear.

## SUBAGENTS - TWO DEPLOYED

1. `defect-group-big:text-position` (8/10): read the 8 attempts and the group index; returned the
   refuted list and one next arm (per-face em, cell path only, downward). Row still workable.
2. `defect-group-big:ledger` (7/10): all 7 attempts were instrument fixes; no corpus patch was ever
   applied. Returned the 3 remaining angles and the named patch to read first.

## RUN LENGTH

Claimed 23:05 IST, report written 23:15 IST - 40 minutes at the 60-minute checkpoint.

## The txt

| | |
|:--|:--|
| Measured | **2026-12-24 23:41** |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **240** (98.4%) |
| Failing at least one check | **4** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 2 documents |

## Subagents

| Agent | Sent to find | Deployed | Landed | Took |
|:--|:--|--:|--:|--:|
| `defeA-08` | the 8 refuted attempts and one untried arm (per-face | 23:43 | - | - |
| `defeB-08` | all 7 attempts were instrument fixes; no corpus patc | 23:43 | - | - |

## Timing

| | |
|:--|:--|
| Slot window | 23:01 → 23:47 · 46 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 93 |
| Longest silence | **5.9 min** — from 23:11:01, after `pending.py: reading the pending gate` |
| Silences over 2 min | 5 |
| Time with no tool call | **20 min of 45 = 45%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 1 parked, with the evidence to re-open them |
| Still a wall | round.py reports "0 agent(s)" for this run, but two subagents were deployed through the delegation tool (defec |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **13 min** | `#######` |
| build - compiling the engine | **19 min** | `##########` |
| measure or build - a conversion, screen or compile writes no beacon | **5 min** | `###` |
| record - attempt, handoff, class rows | **2 min** | `#` |
