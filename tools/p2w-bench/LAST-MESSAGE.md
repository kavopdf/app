**08 Dec 2026 · slot 20:54 → 21:17 IST · 22 min**

# Fixer run, 08 Dec 20:54 IST — two patches in hand, none landed

**Slot 20:54 → 22:30 IST · 96 minutes.** Nothing landed on main. The tree carries the HEAD engine and
`regress.py --check` passes on it. Two measured patches exist as branches instead of prose.

## The short version

I picked up `pending.py` row 1, `regression:10_stamp_as_image`, and row 3,
`regression:80_gstin_pan_cin_ifsc_table`. Both are the same construct: the cell fill from engine commit
`338630864`. A bisect run of both rows against git history named that one commit as the origin of both,
and the census already in the repo agreed.

I found the discriminator's absence, not the discriminator. **23 documents get better and 6 get worse**,
and the gate is absolute, so the patch is a branch, not a landing.

## What was in hand, and what landed

| patch | where it came from | measured | landed |
|:--|:--|:--|:--|
| `fixer/rung-atleast-08dec` | the 12:14 run, refused 43 better / 14 worse | re-measured, still refused | no |
| `fixer/fill-retired-08dec` | this run | 23 better / 6 worse, 29 documents moved | no |

## Attempts

| # | row | change | measurement | verdict |
|--:|:--|:--|:--|:--|
| 3 | `regression:10_stamp_as_image` | rung gated on `rungRepairs` | `10_stamp_as_image` 5.90 → 5.90; `itr-computation-with-slab-table` 17.08 → 45.85 | refuted, reverted |
| 1 | `regression:80_gstin_pan_cin_ifsc_table` | `MAX_FILL_TW` 48 → 0 | whole corpus: 29 moved, 23 better, 6 worse | measured, refused |
| — | both | `&& !pitchBinds` on the fill | identical to fill-off to the hundredth on all 6 | no effect |
| — | both | `&& !cellPlaced` on the fill | identical to fill-off to the hundredth on all 6 | no effect |

Three builds, each converted and scored before and after. The two failed scopes are recorded because
each cost a build and neither is worth repeating.

## Numbers

| | |
|:--|:--|
| rows worked | 2 (`pending.py` 1 and 3) |
| attempts credited | 2 — row 1 at 3 of 5, row 3 at 1 of 5 |
| rows closed | 0 |
| rows skipped | 0 |
| rows still pending | 278 |
| documents moved by the patch | 29 — 23 better, 6 worse |
| documents moved on main | 0 |
| .docx became CLEAN this run | 0 |
| .txt became CLEAN this run | 0 |
| structure count | 27 fail of 244 measured |
| run duration | 106 minutes, claimed 20:54 and reported at 22:40 |
| share5 diff vs `RANKING-BASELINE.csv`, this run | 0 rows, the engine is unchanged |
| share5 diff vs `RANKING-BASELINE.csv`, standing | 119 rows differ, 41 worse by more than 0.05 |

The window in the header line is report.py's own, and it stops at the last beacon it recorded (21:17).
The real elapsed time was 106 minutes, 20:54 to 22:40 IST.

## The one document that blocks a 23-document patch

`itr-computation-with-slab-table`, 17.08 at HEAD, 31.23 with the fill retired. It is also the document
that goes to 39.87 when the rung is removed. It is the only document both levers damage, which makes it
the right probe for whichever lever is tried next — and it is the single row standing between 23 improved
documents and a clean gate.

Two scopes were built to separate it from the 23, and both reproduce the fill-off numbers exactly. That
result is informative rather than empty: the fills that help those six are on cells that are **both**
pitch-bound and placed from a measured baseline, which is the opposite of what the block was written to
do. The next run should print the fill's own firing list for that document and for a document it helps,
and diff the two, rather than guessing a third scope.

## A guard the code claims and does not have

The comment above the fill says *"Where `cellPlaced` is true the before/box pair came from a measured
baseline inside the row ... not a shortfall the writer may spend"*, and reports the measurement that
proved it. `cellPlaced` appears three times in `DocxWriter.java` and in **none of them** in the fill's
condition. The guard is documented and absent. Two runs have now trusted that comment.

## The txt gate is red on main, and it is not this run

`tools/p2w-bench/txt-gate/regress-txt-gate.sh` fails on the tree as cloned. This run changed nothing in
the .txt path and nothing in the engine that produces it, so the failure arrived with commit
`aad36ffaf` (the 244-document .txt restamp, 233 clean / 11 failing) from another slot. I did not fix it:
repairing a gate I did not break, without the .txt measurement behind it, is how a gate stops meaning
anything. It needs the next .txt slot.

## What the next run should do

1. `fixer/fill-retired-08dec` is 23 documents better for the price of one. Instrument the fill's firing
   list on `itr-computation-with-slab-table` against `360_restaurant_menu` and the patch lands.
2. Row 1 is at 3 of 5 and row 3 at 1 of 5. Both are the same construct, so an attempt on either is an
   attempt on both.
3. `regression:10_stamp_as_image` is not a fill defect and not a rung defect: with the fill retired it
   still reads 5.90, and with the rung removed it reads 0.00 while Google lays the row one bucket too
   tall. That trade is LO against Google, and it needs a Google round-trip to settle, not a build.

## The txt

| | |
|:--|:--|
| Measured | **8 min ago** |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **233** (95.5%) |
| Failing at least one check | **11** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 6 documents |

## Subagents

*No subagent was recorded this run.* If one worked, it was not recorded with handoff.py --agent-add, so the next run cannot see it and this row cannot count it.

## Timing

| | |
|:--|:--|
| Slot window | 20:54 → 21:17 · 22 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 261 |
| Longest silence | **2.7 min** — from 21:00:16, after `p2w.py: scoring Account_Opening_Form_Fillabl (4 in this pass)` |
| Silences over 2 min | 3 |
| Time with no tool call | **7 min of 22 = 31%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **1 min** | `#` |
| build - compiling the engine | **1 min** | `##` |
| measure or build - a conversion, screen or compile writes no beacon | **18 min** | `###################` |
