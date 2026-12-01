# Fixer report - 2026-12-01 13:32

```
# P2W Fixer - Run Report

**01 Dec 2026 · slot 13:32 → running IST · 9 min**

> No change was kept this run. The numbers below say what was tried.

## Progress

| Check-instances passing | **3321** of 3524 (94.2%) on 81 documents |
| Check-instances still failing | **203** |
| Kept attempts vs documents clean | **18** classes with a kept attempt, **60** documents clean - a kept attempt is progress inside a class, not a finished document |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| **Self-check** | **2 disagreement(s)** - attempts: RUN.json counter 3 vs ATTEMPTS.json history 2; run window: RUN.json says this run began at 13:32 vs TIMELINE.jsonl records the claim at 13:19, so the window was reset and the duration is short |
| Document-moves this run | **0** — 3 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **43** of the 212 compared (corpus 214) |
| Corpus improvement vs 15 Nov | **-17.12%** — mean 6.15 → 7.20 |
| Regressions | **82** — table-with-no-header-row, boq-tender-bill-of-quantities, very-long-single-column-table |
| Exempt from the LibreOffice comparison | **0** — none |
| **Fixed - Google, every applicable check** | **17** of the **81** re-measured on this engine - **125** of the 206 scored are still on an older engine, and **35** of those were clean on the engine they were measured with |
| Who re-measures them | the **:20 gverify** cron, up to 60 documents a run - about **3** run(s) for the 125 outstanding. Until then "fixed" means fixed on an engine that is not this one |
| Fixed - LibreOffice proxy | 13 of the 212 compared - a renderer the user does not open |
| Not scored - page count did not match | **8** of the 214 gverify saw - a document that drew the wrong number of pages cannot be compared line by line, and it is a defect, not a pass |
| Moved but still open | **30** — improved, not fixed |
| Classes solved | 0 of 36 clear — 36 class(es) still have an OPEN document |
| Working on | `18_displacement` - taken from the pending list (63 still open), not a new class |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 13:32 | **lead** | 0/None | dither of trHeight (240,240,260) built and measured: dy span 26.50->3.74pt, slope 0.036->0.0003, but a pre-existing constant -4pt offset puts every run out (46/47->41/42); offset and slope must land t |
| 13:40 | **reverted** | 0/None | CORRECTION after this run's agent audited it: the trHeight dither was already refuted 4x in FINDINGS (0 of 13 moved, 18-60-59:68); the 0.75pt grid is law since 29 Nov and hRule-inert since 27 Nov. Wha |

## Why nothing moved, in this run's own words

> The first half of this run built a lever that already existed in the repo and had already been refuted, and
> this run's own agent found that out at 13:52. The correction is in the FINDINGS file and in the ledger; what
> is left standing is smaller and true.
>
> `18_displacement` is not 100 documents with 100 bugs. On the four solo-18 documents re-rendered in Google
> this slot it is a constant offset plus a per-row pitch error, and the two have different sizes. On
> `341_shipping_manifest` the offset is about -4 pt, present in HEAD (`top-of-page dy -3.28` in every build
> today), and the pitch error is +0.50 pt per row accumulating to +12 pt down the page.
>
> I built the dither - ask 240,240,260 in a repeating pattern so the running mean is the page's own 13.00 -
> and measured it in Google. It does what it claims: dy span 26.50 -> 3.74 pt, slope 0.036 -> 0.0003, rms
> 2.00 -> 0.30 pt. And it moves the document the wrong way, 46/47 -> 41/42, because the offset it leaves is
> bigger than the drift it removes.
>
> **That is not a new idea and I should have known.** Eight files under FINDINGS carry the word dither, and
> `18-60-59-THREE-CLASSES-ROOT-CAUSED-AND-THE-LEVER-THAT-CANNOT-REACH-1900-fixer.md:68` already records the
> verdict: the dither "rewrote rows on 11 of 13 solo documents and moved 0 of 13". The 0.75 pt grid I
> "discovered" is `18-DISPLACEMENT-LEVERAGE-48-...-29NOV.md:43`'s formula, and hRule-inert is
> `18-displacement-RULED-ROW-PITCH-IS-GOOGLE-ONLY-27NOV-fixer.md:68`. I did not run `hypothesis.py` before
> building, which is the one tool in the repo whose whole job is to stop exactly this.
>
> What the run does leave behind is the **mechanism** behind that "0 of 13", which no earlier file has: the
> dither is aimed at the term that accumulates and the class is dominated by the term that does not. Every
> dither attempt has been aimed at the drift. The next attempt on this class should attack the constant
> offset first, and the file says so.
>
> Fourteen probe Google Docs were trashed after their export. `app/` is clean and no engine change was
> committed. The two-agent step was not taken: `delegate_task` blocks a scheduled run, and the one agent this
> run deployed at the end came back in 48 seconds and corrected the run's main claim, so the blocker in
> BLOCKERS.md is about cost, not impossibility - it is worth re-reading with that in mind.

### The run before this one said

> `18_displacement` is not 100 documents with 100 bugs. On the four solo-18 documents re-rendered in Google
> this slot it is **one arithmetic error repeated once per table row**: 341's source row pitch is 13.00 pt
> and Google lays 13.50, 24 times, which is 12 pt of drift down a single page.
>
> Three probes, each changing one attribute and measured through Drive, say which lever is live.
> `w:hRule` is **inert** here - `atLeast` and `exact` lay the identical row on 320/341/403. The cell's
> `w:before` is **inert on the row** - 165, 155 and 145 all lay 13.50, while the body paragraph gap moves
> 1:1, so the edit landed and the row ignored it. `w:trHeight` is **live but quantised**: 260 -> 13.50,
> 250 -> 13.50, 240 -> 12.75. The step is 0.75 pt, one pixel at 96 dpi - the same grid the 28 Nov run
> found on `35_four_typefaces_one_page`, where the target 19.00 was not on it either. **The two findings
> are one law: Google lays table row heights on a 0.75 pt grid, and 13.00 and 14.00 are not multiples of
> it.** That is why 57 attempts have not moved this class: the engine asks for the right number and the
> renderer rounds it up, every row, forever.
>
> The way out is not a better number, it is a better *sequence*: track the ideal cumulative row bottom and
> give each row the difference, so the error sawtooths inside 0.75 pt instead of ramping to 12 pt. I built
> that and measured it - the drift does stop, dy span 26.50 -> 3.74 pt, slope 0.036 -> 0.0003, rms
> 2.00 -> 0.30 pt. It is not a win on its own, because it exposes a second, independent defect the drift
> was hiding: the table sits about 4 pt high, in HEAD too (`top-of-page dy -3.28` in both builds), and a
> flat -4 pt against a 2.1 pt tolerance is worse than a ramp that starts small - the score goes 46/47 to
> 41/42. So the two must land together, and that is the handover: **offset first, then dither, in one
> patch.** Probe 3b already proved the offset lever is 1:1 and expressible.
>
> All 14 probe Google Docs were trashed after their export. `app/` is clean; the `hRule` build is reverted
> and recorded as a recipe, not a patch, because it was refuted. Nothing was written to the store: the four
> before-measurements reproduced their stored verdicts exactly, which was the control.
>
> > **No agent was deployed, and that is the one part of the brief this run did not do.** On a
> > scheduled run `delegate_task` returns synchronously - BLOCKERS.md has it measured three times, 27 min on
> > 23 Nov, 38.7 min on 26 Nov and again on 30 Nov - so a deploy costs the whole slot with nothing to show
> > while it runs. The slot instead went to eleven Google round-trips that produced
> > two refutations and one measured mechanism. `round.py --release-fixer` refuses a release for 0 agents,
> > so the slot was released with `--force` and this paragraph is the reason.

Accounts share 23% of their significant words - a different account (the cut is 50%).

## The txt

| | |
|:--|:--|
| Measured | **2.2 h ago** |
| Scored | **214** of 214 |
| Clean - every applicable check passes | **210** (98.1%) |
| Failing at least one check | **4** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t12_word_invention` - 3 documents |

## Subagents

| Agent | Sent to find | Deployed | Landed | Took |
|:--|:--|--:|--:|--:|
| `18_dA-04` | is today's row-pitch finding a duplicate, and has th | 13:41 | - | - |

## Timing

| | |
|:--|:--|
| Slot window | 13:32 → running · 9 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 16 |
| Silences over 2 min | 0 |
| Obstacles | 0 cleared · 1 parked, with the evidence to re-open them |
| Still a wall | delegate_task still returns synchronously on a scheduled run and blocks the turn - BLOCKERS.md has it measured |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| report - the report and the chain | **8 min** | `#####################` |
| other - not attributed to a tool | **0 min** | `#` |

The unattributed row is 4 distinct beat(s) that matched no phase. They said:

- `18_displacement -> lead`
- `relay: writing report`
- `relay: report final`
## Best results this round

| Document | Before | After | Change |
|:--|--:|--:|--:|
| `415_inline_images` | 89.04 | 0.00 | -89.04 |
| `411_nested_xobject_transforms` | 31.05 | 0.00 | -31.05 |
| `itr-computation-with-slab-table` | 68.82 | 38.49 | -30.33 |
| `report-2col-table-spanning-both-columns` | 22.58 | 1.18 | -21.40 |
| `600_reviewed_invoice_with_annotations` | 63.08 | 51.25 | -11.83 |

## Next run

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 33 item(s) you can close - run pending.py and take them in its order before the class below. apply PATCHES/ANNOT-CONTENTS-PRINTING-ONLY-01DEC.patch, build, convert --force, then START score-slice.py BY MINUTE 10 - a fresh pod pays 43 min for 213 docs and the store is not in git

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*

```

Written by report.py from committed files only. Every number above is read from
ROUND.json, RUN.json, ATTEMPTS.json, benchmarks/DEFECT-CLASSES.md, benchmarks/RANKING.csv
and benchmarks/RANKING-BASELINE.csv - never remembered, never estimated.
