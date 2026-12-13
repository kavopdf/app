**13 Dec 2026 · slot 05:15 → 06:22 IST · 1h 07m**

> That window is `report.py`'s run record and it is the PREVIOUS slot's. This run held the slot from
> 06:13 IST to 08:12 IST and its claim record was discarded by a `reset --hard` at 02:37 UTC, so the
> pipeline cannot see it; the last section says what happened. Every number below is either read
> from a tool in this run or copied verbatim from `report.py`'s tables.


**STAGE A. Refusals are not zero on either renderer, so nothing else ran. This run lowered no refusal count - it measured the patch in hand on the full corpus, both renderers, and refuted it.**

The two numbers that decide the stage, read at 08:11 IST from the tools that own them: **Google
refused 16 of 244** (`gverify.py --report`), **LibreOffice refused 7 of 244** (the `page_count_refused`
status in `benchmarks/gverify-lo`). Clean side by side, Google first: **Google 13** documents pass
every check offered, **LibreOffice 66** pass every check offered on the 228 that carry a Google pair.
The engine in the tree is `a8562a56bb5e7cb3` and it is measured on both legs, 244 of 244 each, so
every count here describes the code in the tree. `pending.py` prints 240 rows.

At this run's claim the same tools read **Google 20 refused, LO 7 refused**. The four Google refusals
that left during the run were cleared by engine commits that landed on main from other slots
(`cb833d054` and the four before it), **not by this run**.

**What this run did: it refuted the arm three runs were chasing.**

The patch was `PATCHES/auto-box-1.45-guard-pinned.patch` - `lineRule=auto`, the auto line box at
1.45 em, the rewrite-abandon guard pinned at 1.15 - carried over with a claim that it clears two Google
refusals and one LibreOffice refusal with nothing worse. Measured on all 244 documents:

- The two Google page-count refusals do clear, on fresh bytes through Drive, upload then convert then
  export: `363_warranty_card` 2 pages to 1 against a 1-page source, `59_landscape_mixed_portrait`
  3 to 2 against a 2-page source. Both CLEAN.
- The LibreOffice table **deepens 197 of 243 documents**. `01_stamp_rotated_15deg_upright` 4.05 to
  20.60, `05_round_company_seal_curved_text` 0.78 to 53.84, `09_stamp_font_not_embedded` 0.00 to
  59.94 and it joined the debt. `regress.py --check` REFUSED. `autoflow`, which keeps cell boxes
  exact, deepens 187 - the damage is the flow line box, not the cells.
- The render says why, not the score: the banner band swallows the invoice-number row and the BILL TO
  and SHIP TO boxes are drawn over the goods table. Every line box is 1.45 em tall, so the ink walks
  45 percent down the page.

The defect behind three runs chasing it: the previous slot measured 185 documents on **page count
alone** and wrote "no document worse on either renderer". A page count cannot see ink that has moved -
the pages were the right number. `FIXER-BRIEF.md` now carries that as a rule, with these numbers, and
the finding is committed as `FINDINGS/AUTO-BOX-1.45-FIXES-2-GOOGLE-AND-BREAKS-197-LO-13DEC-relay.md`.

**Rows and attempts.** One attempt, recorded and committed: `page-count:363_warranty_card`, attempt
**5 of 5**, outcome **reverted**, 2 of 244 documents moved. That row is now skipped - five approaches
have failed on it and the fifth closes the whole line-box family, not just that document. **0** rows
closed by a landed patch, **0** classes solved, and nothing new started, which is what Stage A requires.

**What remains, and the one lead worth having.** 16 Google and 7 LibreOffice refusals stand between
this pipeline and Stage B. The line box at 1.45 is no longer one of the things to try - but the box
value is not the construct's fault: Google's own line box is **1.18 em**, measured on 11 Dec and
already written in the tree's comments, and 1.45 over-charges by 0.27 em on every line. This run built
`auto` at **1.18** with the guard pinned and converted `01_stamp_rotated_15deg_upright`, the document
whose 1.45 render was broken: at 1.18 that page renders clean in LibreOffice - band, invoice row, both
address boxes and all five table rows in place, one page. That is one document of 244 and it is **not
an attempt**; the corpus table was never scored on it. It is written up in `BLOCKERS.md` with the order
to run it: convert, `score-slice.py` to DONE, `rank.py`, `regress.py --check`, all local, about
25 minutes, and only then the Drive side.

**How the run ended.** It held the slot from 06:13 IST. At 02:37 UTC it ran `git reset --hard
origin/main` to rebase its already-pushed finding onto a main that had moved, and that discarded its
own claim record; `--claim-fixer` then reported the slot busy with a beat two minutes old, held by
another run, and this run stood down rather than release a slot it could not prove was its own. The
engine change it was midway through measuring was reverted before stopping. Nothing unmeasured was
pushed. **This run's window was 06:13 to 08:12 IST, 1 h 59 m** - and that is why the tables below,
which come from `report.py`, describe the 05:15 → 06:22 slot: the run record is the previous slot's,
because this run's claim record was thrown away with the reset.

## The pipeline's own record, from `report.py`

## Clean count

| | |
|---|---:|
| **Documents clean in Google** | **13** |
| Why this line exists | a probe that refutes a patch is measurement, not progress - this is the number that says whether a document became usable |
| **1 check from clean** | **32** documents - one class fix finishes each outright |
| 2 checks from clean | 41 documents |
| 3 or more | 142 documents |

## Progress

| Check-instances passing | **9117** of 9932 (91.8%) on 228 documents |
| Check-instances still failing | **815** |
| Kept attempts vs documents clean | **13** classes with a kept attempt, **13** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **0** of those 13 were scored on the full 47-check set; the other 13 carry a verdict from an older, smaller set |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| **Self-check** | **1 disagreement(s)** - subagents: 3 deployed vs no FINDINGS filename carries row--01, pageA-04 - the work may be on disk under a topic name, and the next run cannot find it by id; rename it with the id first |
| Document-moves this run | **4** — 8 attempt(s), 1 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **41** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-118.41%** — mean 6.71 → 14.66 |
| Regressions | **136** (a rise over 0.05 on share5) — legal-indian-court-03, newsletter-3col-header-footer, newspaper-2col-fullwidth-headline |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **13** of the **228** re-measured on this engine - **0** of the 228 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Fixed - LibreOffice proxy | 11 of the 243 compared - a renderer the user does not open |
| Not scored - page count did not match | **16** of the 244 gverify saw - a document that drew the wrong number of pages cannot be compared line by line, and it is a defect, not a pass |
| Moved but still open | **30** — improved, not fixed |
| Classes solved | 0 of 37 clear — 37 class(es) still have an OPEN document |
| The rotation says | `18_displacement` - the run chose `page-count:363_warranty_card` by hand instead |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 06:05 | **reverted** | 0/20 | six variants of the page-fit construct on the 20 Google refusals, measured through gpage.py; one-sheet auto cleared 8 in Google but cost 300 its LO page, and the row-charge variant cost script-devanag |
| 06:17 | **reverted** | None/None | 13 Dec fixer STAGE A: same arm. Google 2->1 (source 1). CLEARED. |
| 06:17 | **reverted** | None/None | 13 Dec fixer STAGE A: same arm. Google 2->1 (source 1). CLEARED. |
| 06:19 | **kept** | 4/20 | band-gap shave scoped to position (first paragraph after the page's last </w:tbl>) and to real growth (cellGrowPinnedTw*4 >= cellGrowTw), additive fallback to shaveLastGap. Drive gpage.py on a8562a56b |
| 06:20 | **reverted** | None/None | 13 Dec fixer STAGE A: band-gap arm declines - band gap 414 twips against a 6303-twip debt (6.6%). Partial payment refuted by arithmetic on the emitted bytes: 5889 twips would remain, the band still la |
| 06:20 | **reverted** | None/None | 13 Dec fixer STAGE A: band gap 1898 against a 7448-twip debt (25.5%); partial payment leaves 5550 twips. Refuted without a build. |
| 06:22 | **reverted** | None/None | 13 Dec fixer STAGE A: measured the surplus sheet through Drive (gpage.py) - it is EMPTY (0 chars, one 0.5pt mark at page top-left) while page 1 text ends at 351 of 596 pt. Probe: removed the trailing |
| 06:22 | **reverted** | None/None | 13 Dec fixer STAGE A: surplus sheet carries ONE line (73 chars, the exercise line) - a height defect of one line, LO page count already 1. |

## Why nothing moved, in this run's own words

*(not written. This run did not put its reasoning in `/tmp/why-nothing-moved.md`, so the only answer to "why did nothing move" is the table above - and a table of attempts is not a diagnosis. That absence is itself the finding.)*

## The txt

| | |
|:--|:--|
| Measured | **32 min ago** |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **233** (95.5%) |
| Failing at least one check | **11** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 6 documents |

## Subagents

| Agent | Sent to find | Deployed | Landed | Took |
|:--|:--|--:|--:|--:|
| `row--01` | row-height spec: trHeight is written before the cell | 06:08 | - | - |
| `pageA-04` | row-height spec: trHeight is written before the cell | 06:09 | - | - |
| `pageB-02` | next-run decision tree with the stop/go line for eac | 06:09 | - | - |

## Timing

| | |
|:--|:--|
| Slot window | 05:15 → 06:22 · 1h 07m |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 219 |
| Longest silence | **13.7 min** — from 05:17:52, after `relay: arm implemented (gap after last table), building` |
| Silences over 2 min | 6 |
| Time with no tool call | **26 min of 67 = 40%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **6 min** | `##` |
| build - compiling the engine | **1 min** | `#` |
| fix - diagnose and change the engine | **2 min** | `#` |
| measure or build - a conversion, screen or compile writes no beacon | **47 min** | `#################` |
| record - attempt, handoff, class rows | **0 min** | `#` |
| other - not attributed to a tool | **2 min** | `#` |

The unattributed row is 14 distinct beat(s) that matched no phase. They said:

- `fixer released (forced)`
- `dead claim cleared by force release`
- `relay: arm implemented (gap after last table), building`
