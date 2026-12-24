# P2W Fixer - Run Report

**24 Dec 2026 · slot 15:23 → running IST · 32 min**


## Stage, and the arm this run carried

**STAGE B - the frozen snapshot.** Google refused **0** of 243 and LibreOffice refused **0** of 244 on
the page count, so no [page-count] row is the work; the gate is `GATE-SNAPSHOT.json`, which reads
**21 of 68 frozen rows still open** (`snapshot.py`), and `classpick.py` refuses with PENDING FIRST on
those 21. This run took one of them by name: **`defect-group-big:header-footer`** (the row re-keyed
from `defect-group:header-footer` when the group passed 20 items; its 13:51 attempt 1 sits in the
old key).

**The arm: attempt 2 - the band cap plus the continuation-page top gap.**

Attempt 1 (13:51, same day) capped the FOOTERGAP shave at `footBottomTw - 0.90*pageBudgetTw` and left
one lead: subtract the continuation page's top gap. This run built exactly that:

* `Ctx.pageTopGapTw` - the emitted `w:before` of the page's first paragraph (1040 tw asked, **777 tw**
  emitted on `balance-sheet-and-profit-loss`), set at the four `topGap` sites and reset at
  `breakPage`, the per-page reset block and both rewrite resets.
* FOOTERGAP: `shaveCapTw = max(0, min(cellGrowTw, footBottomTw - 0.90*pageBudgetTw - (pageNo>1 ?
  pageTopGapTw : 0)))`; the three shave calls take the cap.

**Measured in Google (primary), `balance-sheet-and-profit-loss`, same source PDF, both builds through
Drive:**

| | HEAD | attempt 1 (cap only) | this attempt |
|---|---|---|---|
| pages source -> Google | 2 -> 2 | 2 -> 2 | **2 -> 2** |
| checks, Google | 45 / 47 | not scored | **46 / 47** |
| failing checks | 18, 44 | 18, 44, 23 | **18 only** |
| page 1 last ink | 640.8 | 782.0 | **782.0** (frac 0.929, in band) |
| page 2 last ink | 623.5 | 740.7 (out of band) | **788.4** (0.936, in band) |
| `18_displacement` med / worst | -11.9 / 194.3 | - | **-11.9 / 40.0** |
| FOOTERGAP gave, page 1 / 2 | 4000 / 3520 | 1177 / 1177 | **1177 / 137** |

`44_header_footer` is cleared; nothing else on the document got worse. **The gate refuses it anyway:**
`regress.py --check` says (1) **32 documents have no verdict on the bytes this build emits**, and
(2) the construct ratchet: `w:before-any` rises **69->70** on `326_itr_computation` and **62->63** on
`381_incident_report_timeline` - both one-page documents where the cap cuts the shave from 2848 tw to
288 tw, so the footer's `w:before` comes back where HEAD had shaved it to nothing. There is no
override, so the engine is reverted, the corpus reconverted at HEAD (`f909929be1cbc03c`), and
`regress.py --check` is **PASS** again.

**Patches in hand: 1 (the arm above). Landed: 0. Rows closed: 0.** The mechanism is banked as
`FINDINGS/defect-group:header-footer-24DEC-CAP-PLUS-TOP-GAP-CLEARS-PAGE-2-AND-BREAKS-THE-CONSTRUCT-MARK-24DEC-fixer.md`
and the row keeps 9 of its 10 attempts.

**Attempts recorded this run: 1** (`defect-group-big:header-footer`, outcome reverted, measured).
**Sub-agents: 2** - a frozen-row readiness audit (named header-footer, margin and
`open:401_trifold_brochure` as the three closest rows) and a read-only code read of the
continuation-page top gap (located the four `topGap` sites and confirmed no `Ctx` field carries a page
top gap). Both are recorded in HANDOFF.

**What remains:** the 21 frozen rows (20 after this one), the cap's formula (`max(0, ...)` is right
only when the body ends well below the band line - next attempt: cap at
`min(cellGrowTw, overrunTw, room)` with `overrunTw = autoTw + cellGrowTw - pageBudgetTw`), and the
32-document measurement debt the cap creates. Clean counts unchanged: **Google 28 of 244, LibreOffice
74 of 244**, refusals 0 and 0.

## Clean count

| | |
|---|---:|
| **Documents clean in Google (every applicable check)** | **28** |
| **Clean - every check offered, derived by truthnow.py** | **28** of 244 |
| Engine the count describes | f909929be1cbc03c |
| Age of that measurement | 88 min |
| Clean across **all** engines | **28** of 244 - the tree-engine number above plus 0 row(s) still carrying an older engine |
| **Documents clean in LibreOffice** | **74** on the engine in the tree, **74** across all engines, 0 refused |
| Why this line exists | a probe that refutes a patch is measurement, not progress - this is the number that says whether a document became usable |
| **1 check from clean** | **44** documents - one class fix finishes each outright |
| 2 checks from clean | 48 documents |
| 3 or more | 123 documents |

## Progress

| Check-instances passing | **9773** of 10592 (92.3%) on 243 documents |
| Check-instances still failing | **819** |
| Kept attempts vs documents clean | **24** classes with a kept attempt, **28** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **0** of those 28 were scored on the full 47-check set; the other 28 carry a verdict from an older, smaller set |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| **Self-check** | **2 disagreement(s)** - subagents: 2 deployed vs no FINDINGS filename carries frozA-01, contB-01 - the work may be on disk under a topic name, and the next run cannot find it by id; rename it with the id first; charter: FIXER-BRIEF says: today       28 clean of 211 scored in Google;  240 clean of 244 in txt vs the stores say: ['today       28 clean of 212 scored in Google;  240 clean of 244 in txt'] - the charter every run reads first is stale; run charter.py --write |
| Queued for re-measure | gverify: 1 row(s) on an older engine, queued for re-measure (243 current: 243 by the byte proof, the rest on the engine stamp because the document is not built on this pod); oldest Google verdict 2026-12-23T01:03:17 (33 h ago); gate watermark: 21 of 68 frozen row(s) still open (taken 2026-12-07 17:06) |
| Document-moves this run | **0** — 2 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **32** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-122.72%** — mean 6.71 → 14.95 |
| Regressions | **145** (a rise over 0.05 on share5) — legal-indian-court-03, product-catalogue-code-left-price-right, script-tamil-01 |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **28** of the **243** re-measured on this engine - **1** of the 244 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Who re-measures them | the **:20 gverify** cron, up to 60 documents a run - about **1** run(s) for the 1 outstanding. Until then "fixed" means fixed on an engine that is not this one |
| Fixed - LibreOffice proxy | 10 of the 243 compared - a renderer the user does not open |
| Moved but still open | **22** — improved, not fixed |
| Classes solved | 0 of 36 clear — 36 class(es) still have an OPEN document |
| The rotation says | `18_displacement` - the run chose `-` by hand instead |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 15:23 | **reverted** | None/None | ATTEMPT 1/6 (24 Dec) - A GROUP FILED CLOSED BY PROSE WHILE ITS OWN DOCUMENT STILL FAILS ITS OWN CHECK IS NOW RE-FILED OPEN FROM THE STORE. Change: findings-group.py gains bodies_by_topic() + closed_is_measured(); pending.py gains _closed_group_refuted() and consults it before trusting _g['closed'].  |
| 15:53 | **reverted** | None/None | ATTEMPT 2 (24 Dec, this run; the row was re-keyed defect-group:header-footer -> defect-group-big:header-footer when the group passed 20 items, its 13:51 attempt 1 is in the old key) - THE BAND CAP PLUS THE CONTINUATION-PAGE TOP GAP CLEARS 44_header_footer ON balance-sheet-and-profit-loss (45/47 -> 4 |

## Why nothing moved, in this run's own words

> Nothing landed because the one arm this run built clears a check and then fails the construct
> ratchet.
>
> The arm: cap the FOOTERGAP shave at the room between the foot's own bottom and the 0.90 band line,
> minus the continuation page's top gap (Ctx.pageTopGapTw, the emitted w:before of the page's first
> paragraph - 1040 tw asked, 777 tw emitted). Measured in Google on balance-sheet-and-profit-loss:
> page 1 last ink 782.0 (frac 0.929), page 2 788.4 (0.936, was 623.5 at HEAD); 46/47 with
> 18_displacement the only failure, med_dy -11.9 unchanged and the worst run 194.3 -> 40.0 pt. That is
> 44_header_footer cleared and nothing else worse.
>
> regress.py --check refused it twice: 32 documents carry no verdict on the bytes this build emits
> (the cap's blast radius), and the construct ratchet sees w:before-any rise 69->70 on
> 326_itr_computation and 62->63 on 381_incident_report_timeline. Both are one-page documents where
> the cap cuts the shave from 2848 tw to 288 tw, so the footer's w:before comes back where HEAD had
> shaved it to nothing. There is no override, so the arm is reverted, the corpus is reconverted at
> HEAD (f909929be1cbc03c) and regress.py --check is PASS again.
>
> Next: the cap's max(0, ...) form is the defect - it is right only when the body ends well below the
> band line. A page whose body ends just above it (326: footBottomPt 771.98 against a 757.8 band line)
> loses almost the whole shave. Cap at min(cellGrowTw, overrunTw, room) with
> overrunTw = autoTw + cellGrowTw - pageBudgetTw, and measure 326 and 381 in Google first.

### The run before this one said

>
>
>
>
>
>
>
>
> Nothing moved because the one arm that DID move something was refused by the second gate.
> The flow-text arm (-Dp2w.flowBox, DocxWriter.anchorBox -> flowFromBox) made
> 20_numbered_list_separate_column_txtpos clean in Google AND LibreOffice (36/42 -> 42/42) and
> lifted admit-card 42/47 -> 43/47, with no Google regression on any of the 5 documents it touched.
> It also cost admit-card one LibreOffice check (46/47 -> 45/47, 59_shape_anchor newly failing), and
> a document that gets worse is not landed. The same measurement refuted the arm as the colour
> row's fix at all: only 1 of the 34 Google-only 13_text_colours failures is written through
> anchorBox; the coloured stamp text goes out through anchorAt()/frameOf().
>
>
>
>
> Accounts share 6% of their significant words - a different account (the cut is 50%).

Accounts share 8% of their significant words - a different account (the cut is 50%).

## The txt

| | |
|:--|:--|
| Measured | **2026-12-24 15:29** |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **240** (98.4%) |
| Failing at least one check | **4** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 2 documents |

## Subagents

| Agent | Sent to find | Deployed | Landed | Took |
|:--|:--|--:|--:|--:|
| `frozA-01` | which of the 21 open frozen rows is closest to closa | 15:56 | - | - |
| `contB-01` | read-only code read: four topGap sites, firstGapCapT | 15:56 | - | - |

## Timing

| | |
|:--|:--|
| Slot window | 15:23 → running · 32 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 43 |
| Longest silence | **22.2 min** — from 15:30:11, after `pending.py: reading the pending gate` |
| Silences over 2 min | 1 |
| Time with no tool call | **22 min of 32 = 69%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **7 min** | `#####` |
| fix - diagnose and change the engine | **22 min** | `###############` |
| measure or build - a conversion, screen or compile writes no beacon | **2 min** | `#` |
| record - attempt, handoff, class rows | **0 min** | `#` |
## Best results this round

| Document | Before | After | Change | Google, every applicable check |
|:--|--:|--:|--:|:--|
| `415_inline_images` | 89.04 | 0.00 | -89.04 | 41/42, failing 18_displacement |
| `checkbox-acroform-08` | 59.75 | 0.32 | -59.43 | 39/42, failing 17_matched_runs, 18_displacement |
| `601_fillable_admission_form` | 52.39 | 0.00 | -52.39 | 38/42, failing 17_matched_runs, 18_displacement |
| `one-page-rotated-180-degrees` | 81.64 | 43.32 | -38.32 | 42/47, failing 18_displacement, 43_within_10pt_x |
| `411_nested_xobject_transforms` | 31.05 | 0.00 | -31.05 | 39/42, failing 04_chars_missing, 17_matched_runs |

## Next run

**Live stage now: B - the pending list.** Google refused 0, LibreOffice refused 0 of 244, pending 158. Read from the store by this report, not from HANDOFF.

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 158 item(s) you can close - run pending.py and take them in its order before the class below. READ FIRST: FINDINGS/22DEC-THE-ROW-IS-A-FOOTER-AT-180PT-PLUS-A-DROPPED-TOP-GAP-PLUS-035PT-A-LINE-22DEC-fixer.md. Row 1 (open:balance-sheet-and-profit-loss) is now attempt 3 of 3 and its three mechanisms are separated and measured: the foot band is -180 pt (the FOOTERGAP shave, refuted as a standalone arm on 22 Dec), page 2 starts 40 pt high (the dropped page-top gap), and both pages' pitch is 0.35 pt per line loose. Line counts are IDENTICAL (173 vs 173) so this is not a flow-length defect. Pay them in the order pitch -> top gap -> foot; the pitch term is measurable on one document in one Drive round trip with gcheck --tag <new> --suffix <new> --keep, so do not spend a corpus conversion before it moves the exported PDF's per-line dy.

> **1 item(s) parked** — each carries what was tried and what would re-open it; see the top of `HANDOFF.md`.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*
