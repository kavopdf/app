# P2W Fixer - Run Report

**20 Dec 2026 · slot 05:23 → running IST · 13 min**

**The run clock on the line above is wrong and this run did not fix it.** It reads minutes from the
round.py beat window; the claim was taken at 05:23 IST and this report was written at 07:20 IST, so
the run took **117 min**. That is `FINDINGS/RUN-WINDOW-RESETS-AND-THE-RUN-LOOKS-SHORT-11DEC-agent.md`,
still open.

## Stage, and the two numbers that decide it

| | |
|:--|:--|
| **Stage** | **B - the pending list.** Both refusal counts are zero, so Stage A has nothing to take |
| **Google refused (page count)** | **0 of 244** |
| **LibreOffice refused (page count)** | **0 of 244** |
| **Documents clean in Google** | **13 of 244** - the number that matters |
| **Documents clean in LibreOffice** | **62 of 244** - the second gate, never quoted alone |
| **Both halves on the engine in the tree** | 244 of 244, both renderers (`gverify.py --report`) |
| **Pending** | **194** rows - 168 closeable by a patch, 0 blocked on a Google measurement, 26 with no verdict |

## Clean count

| | |
|---|---:|
| **Documents clean in Google** | **13** |
| Why this line exists | a probe that refutes a patch is measurement, not progress - this is the number that says whether a document became usable |
| **1 check from clean** | **49** documents - one class fix finishes each outright |
| 2 checks from clean | 46 documents |
| 3 or more | 136 documents |

## Progress

| Check-instances passing | **9759** of 10638 (91.7%) on 244 documents |
| Check-instances still failing | **879** |
| Kept attempts vs documents clean | **17** classes with a kept attempt, **13** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **0** of those 13 were scored on the full 47-check set; the other 13 carry a verdict from an older, smaller set |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| **Self-check** | **6 disagreement(s)** - gverify-lo engines: 1 engine over the 233 row(s) that are not this tree's document vs 11 row(s) are the tree's document and were measured for it; restamped rows: 211 rows carry restamp_at vs those verdicts are inherited, not measured on the engine in the tree; oldest Google stamp: 2026-12-18T08:55:19 (39 h ago) vs the oldest verdict in the store is a day or more old |
| Document-moves this run | **0** — 3 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **37** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-122.57%** — mean 6.71 → 14.94 |
| Regressions | **143** (a rise over 0.05 on share5) — legal-indian-court-03, product-catalogue-code-left-price-right, script-tamil-01 |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **13** of the **244** re-measured on this engine - **0** of the 244 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Fixed - LibreOffice proxy | 10 of the 243 compared - a renderer the user does not open |
| Moved but still open | **27** — improved, not fixed |
| Classes solved | 0 of 39 clear — 39 class(es) still have an OPEN document |
| The rotation says | `18_displacement` - the run chose `regression:payslip-label-left-amount-right` by hand instead |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 05:28 | **reverted** | 0/38 | -Dp2w.autoEm=1.10 measured on the GOOGLE leg for the first time (the 02:44 attempt could not: 'the corpus Google page count is unverified this run'). probe-docx.sh on the built bytes: Google 38/42 unc |
| 05:29 | **reverted** | 0/38 | A DIFFERENT APPROACH: gate the pinned-only auto rewrite behind -Dp2w.pinnedrewrite=0, so a page whose FLOW already fits is written on the exact model instead of being re-laid in the auto construct. Pr |
| 05:35 | **reverted** | 0/38 | -Dp2w.autoBox=advance (the pre-existing flag that makes the auto box exactly the 240-twip advance the reader puts back, so before' = before). Engine rebuilt from the tree, converted with the flag, mea |


## Patches in hand, rows closed, attempts

| | |
|:--|:--|
| **Patches in hand** | **0** - nothing was left in the tree |
| **Landed** | **1 pipeline tool fix**: `pending.py` now deepens a shallow clone before it reads the rung history (`PENDING (243)` -> `PENDING (194)` on the same tree). `regress.py --check` PASS |
| **Engine changes landed** | **0** |
| **Rows closed** | **0** |
| **Attempts** | **3 in ATTEMPTS.json this run**, all on row 1 `regression:payslip-label-left-amount-right`, now at **4 of 5** - `autoEm=1.10`, `pinnedrewrite=0`, `autoBox=advance`, every one measured on **both** renderers. The Progress row above reads 4 because it counts the timeline, not the file |
| **Byte arms** | **3 more**, same document, each a real Google render with no tree change: the foot band's gap at 600, 1000 and 1640 twips |

## Why nothing moved, in this run's own words

> Nothing moved on the clean count, and the reason is a number rather than a shortage of arms.
>
> Row 1 is `regression:payslip-label-left-amount-right`. Its whole Google defect is one rigid vertical
> offset, and it is not the table: the foot band (two runs, `This is a system generated pay slip and `
> and `NPI/PAY/2026/09/0447`) sits 84.06 pt above where the source drew it in Google and 107.08 pt
> above it in LibreOffice, while every table run is within 19.01 pt. The emitted `.docx` writes that
> paragraph with `w:before="0"`, so its gap is zero and it is placed by the flow directly under the
> table. `-Dp2w.debugFlow=1` says the page carries `cellGrowPinnedTw = 3153` and the shave paid 0.
>
> I measured what the band actually needs, as bytes, in Google: adding 50 pt moves it down exactly
> 50 pt (predicted -34.06, measured -34.10); adding 82 pt - 1640 twips - brings it inside tolerance and
> the page stays ONE page. So the gap the page needs is 82 pt and the engine charges 157.65 pt.
>
> That ratio is why no arm lands. Paying the charge in full puts the band 75 pt too LOW; paying it
> nothing puts it 82 pt too HIGH. `-Dp2w.autoEm=1.10` was measured on the Google leg for the first time
> this run and is a Google no-op (38/42, same four failures, med_dy 6.5 -> 7.1) while it is a large
> LibreOffice-proxy win (share5 9.27 -> 5.52) - and Google is primary, so the 185-document page-count
> pass that arm would need buys nothing on the renderer the user opens. `-Dp2w.pinnedrewrite=0` is the
> best LO number any arm has produced on this row (share5 4.44) and it takes Google from 1 page to 2
> and 38/42 to 33/42 - a Stage A refusal, refused on the spot.
>
> What the two together say is the actual finding: the model's own flow sum places the table's bottom
> 82 pt above where the source drew it, and the renderer draws the table at the source's height. The
> engine's growth charge is compensating for the wrong quantity. The arm is therefore not a charge at
> all - it is to place the band at the source's own y, which the converter already holds for every text
> run. I wrote a slack-bounded version of that first and an independent check killed it: the model's
> own slack is 148 twips, so the bound would have refused the fix that is measured to work.
>
> I did not build the anchor arm, because it changes the bytes of every table page and the proof it
> needs is a corpus pass I could not start and finish honestly in this slot. What I could do was make
> the next run's first move a single probe instead of a fifth guess, and fix the tool that told me the
> wrong size of the queue.

## The txt

| | |
|:--|:--|
| Measured | **2026-12-20 04:29** |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **233** (95.5%) |
| Failing at least one check | **11** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 6 documents |

## Subagents

| Agent | Sent to find | Deployed | Landed | Took |
|:--|:--|--:|--:|--:|
| `regrA-03` | independent audit of this run's arithmetic on the fo | 05:33 | - | - |
| `regrB-02` | charge model vs source anchor - named the anchor arm | 05:33 | - | - |

## Timing

| | |
|:--|:--|
| Slot window | 05:23 → running · 13 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 54 |
| Longest silence | **2.1 min** — from 05:26:22, after `row 1 attempt 2: gating the pinned-only auto rewrite behind a property` |
| Silences over 2 min | 2 |
| Time with no tool call | **4 min of 13 = 32%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **5 min** | `#########` |
| fix - diagnose and change the engine | **2 min** | `####` |
| record - attempt, handoff, class rows | **3 min** | `#######` |
| other - not attributed to a tool | **1 min** | `###` |

The unattributed row is 4 distinct beat(s) that matched no phase. They said:

- `fixer: dead claim cleared by a new claim - ran 23 min, last heartbeat`
- `row 1: preparing the autoEm arm, backing up the HEAD cache`
- `row 1 attempt 2: gating the pinned-only auto rewrite behind a property to test it`


### What the timing table cannot see

Its phases restart with the beat window. The real 117 min went roughly: 20 min reading the slot, the
briefs and the tree; 50 min building and rendering nine arms in Google (`probe-docx.sh` at 14-16 s a
render) and rebuilding the engine three times; 15 min on the two independent checks and the
correction they forced; 30 min on the finding, the tool fix, the gate and this report.

## Next run

**Live stage: B.** Google refused 0, LibreOffice refused 0 of 244, pending 194, Google clean 13,
LibreOffice clean 62. Row 1 is `regression:payslip-label-left-amount-right` at 4 of 5 attempts.

**Do not build a charge on that row, and do not build the source anchor either.** This run measured
that the foot band needs **1640 twips (82 pt)** where the engine charges **3153 (157.65 pt)**, and
that the 82 pt is the model's own flow error, not the renderer's growth (which is about **2 pt** at
that point). It then found the reason the anchor cannot simply be written: on
`mutual-fund-statement` the band's own source y is **6.4 pt** from a configuration measured to render
**3 pages**, while on the payslip the same arm is measured safe at one page. The engine cannot tell
those two apart, because the difference is how tall the renderer draws the table above the band.

So the honest next arm is a **per-document** verdict, not an engine rule: place the band at its
source y only where a Google render says the page still lands at its source page count. The probe
that starts it is section 6b of
`FINDINGS/20DEC-ROW1-PAYSLIP-THE-FOOT-BAND-IS-82PT-HIGH-AND-THE-PAGE-HAS-ROOM-20DEC-relay.md`, and
section 6a there is the warning that must be read with it.

**Three questions this run closed, so no later run reopens them.** `-Dp2w.autoEm=1.10` is a **Google
no-op** (38/42 unchanged, same four failures, med_dy 6.5 -> 7.1) against a large LibreOffice win
(share5 9.27 -> 5.52); the 185-document page-count pass it would need buys nothing on the renderer
that counts. `-Dp2w.pinnedrewrite=0` reaches the best LO number on this row (4.44) and takes Google
from 1 page to 2 - a Stage A refusal. `-Dp2w.autoBox=advance` is a Google no-op and costs two LO
thresholds (share10 0.00 -> 1.59, max 4.32 -> 8.64) to buy one (share5 -> 7.36).

**And the queue is 194, not 243.** `pending.py` printed 243 on this run's shallow clone and 194 on
the same tree deepened; the tool now deepens its own clone, verified both ways this run.
