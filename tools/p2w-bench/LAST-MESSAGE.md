**11 Dec 2026 · slot 02:54 → running IST · 13 min · Stage A**

## Stage A, and the two numbers that decide it

Google page-count **refused 22**, LibreOffice page-count **refused 8**. Both above zero, so Stage A
was the only work and `[page-count]` the only row taken. No new class, no pending row, no matrix work.

Neither refusal count moved this run. What moved is the knowledge: the first measurement that puts
Google's page and the model's page side by side on a refused document, block by block, in points.

## The clean counts, side by side, Google first

| | Google (primary) | LibreOffice (secondary) |
|:--|--:|--:|
| page-count refusals | **22** | **8** |
| documents passing every check | **13** - the **222** re-measured on this engine | **67** of **244** |
| measured on the engine in the tree | 244 of 244 | 244 of 244 |

Both are quoted on their own basis: 13 is `gverify.py --report`'s count over the 222 documents that
carry a Google score (the other 22 are refused and score nothing); 67 is the count of
`benchmarks/gverify-lo/` records whose `ok` is true, over all 244.

## Patches in hand, and which one landed

**None landed. Two were built, measured through Drive, and reverted.**

| arm | what it changed | `.docx` touched | Google pages on `300_prescription_rx` |
|:--|:--|--:|--:|
| HEAD (control) | — | — | **2** |
| `shaveLastGap` skips a zero gap | it read the page's last `w:before`, the hairline carrier's `0` | 10 of 244 | 2 |
| rewrite budget − `cellGrowTw` | `FOOTERGAP grow=1535 gave=781`, rewrite 16664 → 15031 tw | 10 of 244 | 2 |

Both reverted with `git checkout -- DocxWriter.java`. Neither cleared a refusal, so neither is a fix;
`regress.py --check` also refused both with "An unmeasured change is not a pass." The 10-document
blast radius of each is in the finding so the next run does not have to rediscover it.

Seven byte-level arms were also measured in Google on the same document and all left it at 2 pages:
`docGrid` `linePitch` 240, the grid removed, `w:line` 240 → 160, `w:before` scaled 0.995/0.990/0.980,
and 300/500/800/1200 tw taken out of the 7754-twip gap.

## The measurement that is the run's product

The model's page ends at **833.2 pt** of 841.9. Google's own export puts the model's line 12 at
**417.2 pt** where the model puts it at **312.0**, and the last body line at **836.4 pt** where the
model puts it at **739.0** — **97 pt**, accumulated entirely across the two tables. Google's
line-to-line pitch is *shorter* than the model's (11.5 pt against 13.8), so the error is not the line
box: it is `cellGrowTw`, **1535 tw = 76.8 pt** on this page, deliberately kept out of every budget.

## Rows closed, attempts, and on which rows

| | |
|:--|:--|
| row | `00_page_count` — still **OPEN**, 22 refusals remain |
| attempts this run | **1 reverted**, recorded as attempt 14 on `00_page_count`, 0 of 244 moved |
| rows closed | **0** — a row closes when the class does |
| documents moved | **0** |

## A number that was lying, found on the way

`FIXER-BRIEF.md`'s charter block still read "today 0 clean of 38 scored in Google" against the
stores' 13 clean against 222 scored. `report.py`'s self-check caught it; `charter.py --write` refreshed it and the
self-check now reads "every field agrees with its second source". Committed with this report.

## The txt

| | |
|:--|:--|
| Measured | **46 min ago** |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **233** (95.5%) |
| Failing at least one check | **11** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 6 documents |

## Subagents

One: a `general-purpose` census of all 22 Google-refused documents. It measured `writtenTw`,
`googleExtraTw` and `pgMar top` for each and found all 22 are `model-fits-google-refuses`, slack
**+158 to +4907 tw**. Recorded with `handoff.py --agent-add`.

## Timing

| | |
|:--|:--|
| Slot window | 02:54 → running · 13 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 40 |
| Longest silence | **5.5 min** — from 02:58:27, after `Stage A: measuring why 370_offer_letter spills - model says 322tw slac` |
| Silences over 2 min | 2 |
| Time with no tool call | **9 min of 13 = 71%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |

### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **5 min** | `#########` |
| build - compiling the engine | **2 min** | `####` |
| measure or build - a conversion, screen or compile writes no beacon | **5 min** | `#########` |

## What remains

22 Google refusals, 8 LibreOffice refusals, 249 pending rows. The next lever, in order:

1. Charge `cellGrowTw` into the auto rewrite's **fitted height and its post-rewrite shave test**, and
   measure `300_prescription_rx` in Google before anything else. Subtracting it from the rewrite
   *budget* alone was measured this run and is not enough.
2. `shaveLastGap()` must take a gap that can **pay** `wantTw`, not the nearest non-zero one — on this
   page it finds 31 tw where 1371 tw sat one paragraph up.
3. `fitReserveTw` stays at 96 on a rewritten page unless `autoRewriteTw > pageBudgetTw`; the rewrite
   that lands *just under* the paper is exactly the case that needs the 400 reserve.

**How long:** 13 minutes at the time this table was written (`report.py` owns the clock).
