# P2W Fixer — Run Report

**15 Dec 2026 · slot 04:20 → 05:03 IST · 43 min**

STAGE A. Both refusal counts are above zero, so `[page-count]` was the only row available, and
nothing else was touched. Engine in tree `ee5a5b45773ee07f`, unchanged at the end of the run.

## Clean count

| | |
|---|---:|
| **Documents clean in Google** | **13** |
| Why this line exists | a probe that refutes a patch is measurement, not progress - this is the number that says whether a document became usable |
| **1 check from clean** | **32** documents - one class fix finishes each outright |
| 2 checks from clean | 42 documents |
| 3 or more | 142 documents |

**The two numbers that decide the stage, side by side:** Google refused (page count) **15 of 244**,
LibreOffice refused (page count) **6 of 244**. Both above zero, so STAGE A holds. Google is primary;
nothing here traded a LibreOffice refusal for a Google one.

## The slot was dead and was released

`round.py --phase` read `fix`. `ROUND.json` on origin held `fixer_started` **25.7 min** old with
`fixer_last_beat` **65.1 min** old — the beat predated the claim, so the run that took it never beat
once. `CLAIM_STALE_MIN` for the fixer is 45. Released with `--force`, reason recorded in
`BLOCKERS.md`, re-claimed at 04:20.

## Patches in hand, and what landed

**Nothing landed on the engine.** Two arms were built, converted on all 244 and measured on both
renderers; both were refused by their own numbers. What landed is the findings and the state.

| arm | LibreOffice pixel leg | Google page count | verdict |
|---|---|---|---|
| **A1** cumulative spacer ledger made live | 19 of 244 `document.xml` changed, 0 `.txt`; **0 worse, 0 better** — `share5` identical to 2 dp on all 19 | 19 of 19 measured through Drive, **0 of 15 refusals cleared** | inert |
| **A2** spacer split OFF (`spacerFrac=0`) | not scored — refused on the Google leg first | **041122 12→15, Fillable 12→16, Prakashan 13→20**, itr 2→2 | refuted, three documents much worse |
| **A3** hairline vertical anchor lift | **0 of 244 `document.xml` changed** | not reached — nothing changed to render | inert, and it corrects the audit |

**A1 was a real defect.** `Ctx.spacerSplitTw` (`DocxWriter.java:1680`) carries the javadoc "the guard
is cumulative: a page with two tables spends its slack once, not twice" and is **read nowhere** — the
`roomTw` clamp that consulted it was replaced by `SPACER_SPEND_FRAC = 0.70` on 27 Nov. Implementing
the promise literally changed 19 documents' bytes and moved no page on either renderer. The construct
keeps `before + line = spacerTw`, so it cannot move LibreOffice by construction, which is exactly
what a page-count arm needs; in Google it removes 68–95 twips per gap without crossing a boundary.

**A2 is the result worth keeping.** Removing 70 % of the split costs three documents 3, 4 and 7
pages. **The spacer split is load-bearing, and no arm on the 15 Google refusals may reduce it.**
Every shave arm on this class has been pushing in that direction.

**A3 was the audit's gift and it was a mirage.** The per-page audit reported that exactly one page of
41 is over the paper in a measurable renderer — `401_trifold_brochure` p1, LibreOffice ink 595.35 pt
on a 595.30 pt sheet, over by one twip. That is exactly the shape of a cheap win, so the lift was
built. Instrumented with `-Dp2w.debugAnchorBottom=1`, the lowest anchored box on that page sits at
**545.40 pt** — 50 pt inside the sheet. The twip was LibreOffice's own stroke on a band drawn to the
page edge. **0 of 244 documents changed.** The audit's page table and its six named mechanisms stand
and reproduce; its ranking does not, and the file now carries a correction at the top saying so.

All three arms reverted: engine rebuilt, corpus re-converted, **0 of 244** `word/document.xml` and
**0 of 244** `.txt` differing from a clean HEAD build, `.stamp` back on `ee5a5b45773ee07f`,
`regress.py --check` **PASS**. Google refusals 15 and LibreOffice refusals 6, before and after.

## Progress

| Check-instances passing | **9157** of 9974 (91.8%) on 229 documents |
| Check-instances still failing | **817** |
| Document-moves this run | **0** — 5 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| **Fixed - Google, every applicable check** | **13** of the **229** re-measured on this engine |
| Fixed - LibreOffice proxy | 11 of the 243 compared - a renderer the user does not open |
| Not scored - page count did not match | **15** of the 244 gverify saw - a document that drew the wrong number of pages cannot be compared line by line, and it is a defect, not a pass |
| Classes solved | 0 of 37 clear — 37 class(es) still have an OPEN document |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 04:40 | **reverted** | None/None | autoslack scope corrected to (written+googleExtra)>budget with the depth derived as the page's own debt: built, 244 converted, 34 of 244 differ from HEAD, full-corpus pixel measured on 221dfa9e2e13f84 |
| 04:40 | **reverted** | None/None | two forms of the same shave, both measured. (a) corrected scope + derived debt: this page unchanged 14.67->14.67 on the full corpus. (b) trailing-only form (shave only a gap with no ink after it, so d |
| 04:46 | **reverted** | 0/15 | spacer-split cumulative ledger made live (Ctx.spacerSplitTw read for the first time): 19 of 244 document.xml changed, 0 .txt; LibreOffice pixel leg 0 worse / 0 better on all 19 (share5 identical to 2d |
| 04:47 | **reverted** | 0/15 | spacer split OFF (SPACER_SPEND_FRAC=0, the pre-27-Nov w:line-only declaration) on the four refused table documents, measured through Drive with unique names: 041122 12->15, Fillable 12->16, Prakashan |
| 05:03 | **reverted** | 0/15 | hairline vertical anchor lift: lift an upright page-positioned anchored box back onto the sheet when it overhangs the foot by at most 2 pt. Aimed at 401_trifold_brochure p1, the one page of 41 the aud |

Rows closed: **zero.** Three attempts by this run, all recorded and all `reverted` at `0 of 15
moved` — attempts 4 and 5 on `page-count:itr-computation-with-slab-table`, attempt 56 on
`00_page_count`. The other two rows in the table above are the run whose claim was dead. A2 closes
the *direction*, not the row; A3 closes the audit's headline.

## The txt

| | |
|:--|:--|
| Measured | **3.7 h ago** |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **233** (95.5%) |
| Failing at least one check | **11** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 6 documents |

## Subagents

| agent | what it returned |
|---|---|
| `page-count-arms-triage` | 52 page-count arms across both findings directories, **44 tried and measured, 8 untried**, every line number re-read in the tree — `FINDINGS/16DEC-PAGE-COUNT-ARMS-TRIED-AND-UNTRIED-VS-THE-15-google-refusals.md` |

One agent, not two. It ran inside the turn rather than in the background (an unattended run has
nobody to answer later), so it consumed wall time instead of running beside the work; a second was
not deployed for that reason and the run says one rather than claiming two.

Its top three untried arms: the newspaper band double-charge (`:3935`, `:4019`, `:6255-6272`); 401 as
a shaded single-cell table instead of a page-relative anchored rectangle (`:3062`); one shape per
drawn path instead of one per fragment (`:1571`, `:7814` — 2,653 shapes for one source image on
`041122`).

## Timing

| | |
|:--|:--|
| Slot window | 04:20 → 05:03 · 43 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 135 |
| Longest silence | **9.8 min** — from 04:48:56, after `pending.py: reading the pending gate` |
| Silences over 2 min | 4 |
| Time with no tool call | **24 min of 43 = 57%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |

### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **6 min** | `###` |
| fix - diagnose and change the engine | **13 min** | `#######` |
| measure or build - a conversion, screen or compile writes no beacon | **20 min** | `###########` |
| record - attempt, handoff, class rows | **1 min** | `#` |

## Why nothing moved, in this run's own words

Both arms this run were the same idea in different clothes — take height out of a page Google spills
— and both were measured on all 244, so the answer is not an opinion.

**The ledger arm was the one arm on the map that could not cost the pixel leg, and that is exactly
why it is worth recording.** It keeps `before + line = spacerTw` to the twip, so LibreOffice and Word
lay the identical page: measured, `share5` identical to two decimals on all 19 changed documents. In
Google it does what the javadoc always claimed and takes 68–95 twips out of each gap past the first —
and no page boundary crosses, because the pages it touches are over by more than that.

**The direction it implies is refuted, and hard.** If reducing the split does nothing, the obvious
next question is whether the split is the lever at all. Setting `SPACER_SPEND_FRAC = 0` — the
`w:line`-only declaration the engine had before 27 Nov — took `041122` from 12 pages to **15**,
`Fillable` from 12 to **16**, and `Prakashan` from 13 to **20**. Removing 70 % of the split costs a
document that was already 3 pages over another 7. The split is not slack to be trimmed; it is
holding the table pages together, and every shave arm on this class has been pushing against it.

So the honest state of the class is: the model is wrong about these pages by more than
`GOOGLE_UNDERCOUNT_TW`, the rewrite already lands five of them under the sheet with 158–649 twips to
spare, and the one lever that was cheap and safe moves nothing. What closes these pages is a change
to the height model that moves no mark — which is what the triage file's untried arms are for, and
why the next run should start there rather than at another construct.

## Next run

STAGE A is still the only work: Google refused 15, LibreOffice refused 6. `[page-count]` is the only
row. **Read `FINDINGS/16DEC-PAGE-COUNT-ARMS-TRIED-AND-UNTRIED-VS-THE-15-google-refusals.md` before
building anything** — it holds the 44 arms that are already measured and the 8 that are not, with
line numbers verified in the tree, and it exists so a run stops paying for the same refutation twice.
**Hard constraint added this run: the spacer split may not be reduced** (measured, three documents,
3/4/7 pages worse). `-Dp2w.spacerFrac` is the one-build way to test any spacer arm; it was not kept,
because an engine commit carrying a reverted arm is a change nobody measured.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md,
TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never
estimated.*
