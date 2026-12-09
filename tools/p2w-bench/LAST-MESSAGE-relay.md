# P2W Relay - Run Report

**09 Dec 2026 · slot 10:59 → running IST · 2h 18m**

> No change was kept this run. The numbers below say what was tried.


## Relay verdict: stood down, the slot is held and beating

Phase is `fix`. The fixer slot is held and its beacon was 11 minutes old when I read it - inside the
45-minute stale window - so I released nothing, claimed nothing and touched no row. The header above is
report.py's for the run holding the slot; I made no attempt, so there are no attempt rows of mine.

### What I measured

| | at 13:15 IST | at 13:18 IST |
|:--|--:|--:|
| Google refusals (`gverify.py --report`) | **190** | **190** |
| Google clean | **0** of 244 | **0** of 244 |
| Google scored, not refused | **54** | **54** |
| pending.py rows | **300** | **300** |
| patches in hand | 0 | 0 |
| rows closed | 0 | 0 |
| attempts made | 0 | 0 |

Refusals did not move because nothing moved. `refused` is 190, so per HARD RULE 0 the only work that
exists is a `[page-count]` row, and that row needs the slot.

### Why stood down and not taken

`round.py --phase` = `fix`. `status.py`, the read-only reader, printed: verdict SILENT, claim 11 min old,
last beacon 11 min ago, doing `corpus-slice: 16 of 16 converted`, 0 attempts. `round.py --claim-fixer`
answered `fixer busy - last activity 10 min ago (stale after 45 min)`. A beacon that young is inside
`CLAIM_STALE_MIN = 45`, so by the only evidence the tree carries the holder is alive, and STEP 0 says
release nothing, take nothing, stop. A quiet slot is not a dead one.

The ledger says the same in the other direction: BLOCKERS.md, 07 Dec - of the last 60 fixer runs, zero
ended on their own terms and 42 were killed by a force release, and releasing a run that is still
beating is the historically harmful move.

### The defect this run did find

The slot has been held with **0 attempts** recorded, and report.py's own timing below shows 122 minutes
with no tool call and a 109-minute silence. BLOCKERS.md left this open on 07 Dec - "if the slot ends
again with 0 attempts the conversion step is spending the slot, and that is the thing to change". It has
recurred. The lever is the conversion step's beacon interval, not the refusal class, and it is not a
patch I can measure from outside the slot.

## Clean count

| | |
|---|---:|
| **Documents clean in Google** | **0** |
| Why this line exists | a probe that refutes a patch is measurement, not progress - this is the number that says whether a document became usable |
| **1 check from clean** | **4** documents - one class fix finishes each outright |
| 2 checks from clean | 4 documents |
| 3 or more | 46 documents |

## Why nothing moved, in this run's own words

*(not written. This run did not put its reasoning in `/tmp/why-nothing-moved.md`, so the only answer to "why did nothing move" is the table above - and a table of attempts is not a diagnosis. That absence is itself the finding.)*

### The run before this one said

> One patch was in hand and it works; it could not land, and the reason is not the patch.
>
> The patch removes the OCR paragraphs from a scanned page's .docx. Measured with a synthetic
> .ocr.json sidecar so ConvertAll's OCR hook actually fires: word/document.xml carries 3 <w:t> at HEAD
> and 0 with the change, and the 41-check LibreOffice suite goes 38/41 -> 41/41 on scan-receipt-07,
> hand-note-ruled-01 and hand-note-plain-02. share5 does not move at all (scan-tilted-08 is 0.23 with
> the OCR text in the docx and 0.23 without it), so the change cannot make a document worse on the
> metric the gate reads.
>
> The gate refuses it anyway, on four documents: scan-tilted-08 0.17 -> 0.23, scan-form-shadow-06
> 0.84 -> 0.90, hand-note-ruled-01 13.88 -> 14.23, scan-form-clean-05 1.06 -> 1.39. Those four numbers
> reproduce exactly with the patch REVERTED and the engine rebuilt from HEAD. So the committed
> RANKING.csv carries four rows that a build of this tree cannot write, and any run that re-measures
> the corpus is refused for regressions it did not cause. That is why this run landed no measurement
> and why the last several runs could not either.
>
> Ruled out, each by measurement: the OCR text (0.23 either way with a sidecar), the render cache (0.23
> on four fresh renders of four copies), and this patch (0.23 with it reverted). scan-tilted-08 reads
> 0.17 on seven of the last eight table commits and 0.23 on the two written by engine 8b03cf425af2.
>
> What landed instead is the finding, so the next run does not have to re-derive it.
>
>
>
> Accounts share 4% of their significant words - a different account (the cut is 50%).

## The txt

| | |
|:--|:--|
| Measured | **1.0 h ago** |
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
| Slot window | 10:59 → running · 2h 18m |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 222 |
| Longest silence | **109.0 min** — from 11:28:11, after `pending.py: reading the pending gate` |
| Silences over 2 min | 4 |
| Time with no tool call | **122 min of 138 = 89%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **2 min** | `#` |
| build - compiling the engine | **6 min** | `#` |
| measure or build - a conversion, screen or compile writes no beacon | **2h 08m** | `#####################` |
## Best results this round

| Document | Before | After | Change | Google, every applicable check |
|:--|--:|--:|--:|:--|
| `415_inline_images` | 89.04 | 0.00 | -89.04 | 41/42, failing 18_displacement |
| `one-page-rotated-180-degrees` | 81.64 | 20.07 | -61.57 | page count did not match |
| `checkbox-acroform-08` | 59.75 | 0.32 | -59.43 | 40/42, failing 18_displacement, 51_field_values |
| `600_reviewed_invoice_with_annotations` | 63.08 | 8.22 | -54.86 | 40/44, failing 18_displacement, 23_line_pitch |
| `601_fillable_admission_form` | 52.39 | 0.00 | -52.39 | 39/42, failing 18_displacement, 23_line_pitch |

## Next run

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 300 item(s) you can close - run pending.py and take them in its order before the class below. GATE IS OPEN (06 Dec 04:24 run): google_safe.py now records the engine in GOOGLE-SAFE-MARK.json and the mark is re-stamped to this tree with its reason on the record; the docx table was re-measured 243/243 on ebbffd9f and measure_gate says READY. regress.py --check PASSES. So an engine change can be committed again for the first time since 04 Dec - convert, measure, commit. Do NOT re-measure the docx corpus unless the engine moves. The 84 regressions against 15 Nov are confirmed real at this engine (worst: table-with-no-header-row +45.97) and are the first item in pending.py.

> **1 item(s) parked** — each carries what was tried and what would re-open it; see the top of `HANDOFF.md`.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*
## Relay housekeeping and what remains

`round.py --heartbeat --doing "relay: cloned, checking the slot"` ran once at clone time as the prompt
orders, and its state writes were reverted with `git checkout -- tools/p2w-bench/` before anything else;
`git status` is clean. I did not run `--release-fixer`, because the beacon is fresh, and I did not claim.

The first `[page-count]` row is still unclaimed and is still the only work that counts: 190 refusals, 0
Google clean, 54 scored. The next run that finds the beacon older than the 45-minute window should
force-release, claim, and take the first `[page-count]` row - not a regression row, not a defect-group,
not a txt class.

This run was short: clone, phase, status, refusal count, stand down.
