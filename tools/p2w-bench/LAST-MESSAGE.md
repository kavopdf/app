# P2W Fixer - Run Report

**22 Dec 2026 · slot 22:21 → running IST · 28 min**


## Clean count

| | |
|---|---:|
| **Documents clean in Google** | **21** |
| Clean across **all** engines | **21** of 244 - the tree-engine number above plus 0 row(s) still carrying an older engine |
| **Documents clean in LibreOffice** | **70** on the engine in the tree, **70** across all engines, 0 refused |
| Why this line exists | a probe that refutes a patch is measurement, not progress - this is the number that says whether a document became usable |
| **1 check from clean** | **47** documents - one class fix finishes each outright |
| 2 checks from clean | 49 documents |
| 3 or more | 127 documents |

## Progress

| Check-instances passing | **9785** of 10637 (92.0%) on 244 documents |
| Check-instances still failing | **852** |
| Kept attempts vs documents clean | **19** classes with a kept attempt, **0** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **0** of those 0 were scored on the full 47-check set; the other 0 carry a verdict from an older, smaller set |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| **Self-check** | **1 disagreement(s)** - charter: FIXER-BRIEF says: today       0 clean of 30 scored in Google;  233 clean of 244 in txt vs the stores say: ['today       0 clean of 31 scored in Google;  233 clean of 244 in txt'] - the charter every run reads first is stale; run charter.py --write |
| Restamp proof | 153 restamped row(s): 153 carry the word/document.xml this tree builds, so each verdict is true of this engine by the byte proof OWNERSHIP.md 4b allows |
| Queued for re-measure | oldest Google verdict 2026-12-18T08:55:19 (104 h ago); gate watermark: 21 of 68 frozen row(s) still open (taken 2026-12-07 17:06) |
| Document-moves this run | **0** — 4 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **33** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-122.60%** — mean 6.71 → 14.95 |
| Regressions | **143** (a rise over 0.05 on share5) — legal-indian-court-03, product-catalogue-code-left-price-right, script-tamil-01 |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **21** of the **244** re-measured on this engine - **0** of the 244 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Fixed - LibreOffice proxy | 10 of the 243 compared - a renderer the user does not open |
| Moved but still open | **23** — improved, not fixed |
| Classes solved | 0 of 38 clear — 38 class(es) still have an OPEN document |
| The rotation says | `18_displacement` - the run chose `open:364_event_ticket` by hand instead |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 22:40 | **reverted** | 0/42 | anchorkeep=0 REFUTED before any Google call: converted document.xml is byte-identical to HEAD (sha256 3c32945383192769, 67135 bytes, 88 anchors). The engine census reports zeroGapAnchored=0 on this page, so no anchored box here is in the zero-gap class the property governs and p2w.anchorkeep has no  |
| 22:40 | **reverted** | 0/42 | lineRule=auto REFUTED on the LibreOffice leg, the secondary gate that must not get worse: soffice render compared block-by-block to the source PDF is within 1.6 pt at HEAD (exact hairlines) and moves to -13.4 pt (ATTENDEE) and -13.3 pt (TICKET NO.) under auto. The arm trades LO correctness for an un |
| 22:48 | **reverted** | 0/42 | lineRule=auto with the em swept, 1.15/1.18/1.20: the LO residual is not an autoEm calibration error. soffice block deltas vs the source PDF are 1.15 -> -13.4, 1.18 -> -14.9, 1.20 -> -15.8 at ATTENDEE; all worse than HEAD's <=1.6 pt and monotone, so no em value rescues the construct for LibreOffice.  |

## Why nothing moved, in this run's own words

> Row 1 `364_event_ticket` and row 2 `401_trifold_brochure` are ONE class, and three arms were
> falsified by measurement on it, not skipped.
>
> Both documents are built entirely from hairline `w:lineRule="exact"` flow paragraphs (22 of 22 and
> 31 of 31; 21 and 25 of them with `w:line` under 20 twips). LibreOffice honours `exact` and renders
> both correctly - every block within 1.6 pt of the source PDF. Google does not implement `exact`, so
> each hairline paragraph advances long and the error accumulates down the page: 85.9 pt median /
> 245.3 pt worst on 364, 74.9 / 99.4 on 401, with the displacement growing from the top of the sheet
> to the bottom.
>
> Arm 1, `-Dp2w.anchorkeep=0`: the 88 anchored shapes made it look live, but the converted
> `word/document.xml` is byte-identical to HEAD (sha256 3c32945383192769) because the engine's census
> reports `zeroGapAnchored=0` - no anchored box here is in the class the property governs.
>
> Arm 2, `-Dp2w.lineRule=auto`: the transform changes the document, but rendered in LibreOffice the
> same blocks move from within 1.6 pt to -13.4 pt. LibreOffice is the secondary gate and a document
> that gets worse there is not landable, so no Google call was spent.
>
> Arm 3, the same with the em swept: 1.15 -> -13.4, 1.18 -> -14.9, 1.20 -> -15.8 at ATTENDEE. Monotone
> away from zero, so the residual is not an `autoEm` calibration error and no em rescues `auto`.
>
> The fourth lever checked: `p2w.pagepos` is the only property that could turn flow text into anchored
> text, and it is already on at HEAD - `-Dp2w.pagepos=0` reproduces HEAD byte-for-byte on both
> documents. So there is no "anchor the text" arm left to flip.
>
> The class is therefore a complement: `exact` is right for LibreOffice and wrong for Google, `auto`
> the reverse, and the anchoring lever is already spent. The fix is an engine change in WHAT gets
> anchored - not a property - and that must be built, converted across 244 and regression checked.
> Rushing it inside the remaining minutes of this slot would risk a regression across the corpus, which
> the non-negotiables forbid, so it is written up in BLOCKERS.md and the finding instead.

### The run before this one said

> Row 1 `364_event_ticket` (Google 37/42, LO 41/42) was worked and both arms were falsified by
> measurement, not skipped.
>
> The document is one A4 page, `w:pgMar w:top="1550"`, 22 top-level flow paragraphs and 88 anchored
> drawings. Every flow paragraph is `w:lineRule="exact"` with a hairline `w:line` (1-13 twips) and the
> pitch carried in `w:before`.
>
> The measurement that decides the row: render the HEAD docx with `soffice` and compare text blocks to
> the source PDF, and LibreOffice is correct to within 1.6 pt on every block. Google displaces the same
> document 85.9 pt median, 245.3 pt worst, and the error GROWS DOWN THE PAGE (+95 near the top, +245 at
> the ticket number). That is cumulative, not a fixed offset: Google does not implement
> `lineRule="exact"`, so each of the 22 hairline paragraphs advances by more than the pitch the PDF
> drew and the error sums.
>
> Arm 1, `-Dp2w.anchorkeep=0`: the 88 anchors made it look live, but the converted `word/document.xml`
> is byte-identical to HEAD (sha256 3c32945383192769, 67135 bytes) because the engine's census reports
> `zeroGapAnchored=0` on this page - no anchored box is in the class the property governs. A property
> that leaves the document byte-identical cannot move a check.
>
> Arm 2, `-Dp2w.lineRule=auto`: the transform does change the document (67121 bytes), but rendered in
> LibreOffice the same blocks move from within 1.6 pt to -13.4 pt (ATTENDEE) and -13.3 pt (TICKET NO.).
> LibreOffice is the secondary gate and a document that gets worse there is not landable, so no Google
> call was spent on it.
>
> So the row is a complement: `exact` is right for LibreOffice and wrong for Google, `auto` the
> reverse. No `w:line`/`w:lineRule` pair serves both, which is why three line-box arms before this run
> and these two all failed on the same row. The remaining route is not a line construct at all: the flow
> must stop being 22 hairline paragraphs - either the text is anchored the way the frame already is, or
> the pitch is paid in `w:before` alone with `w:line` inside Google's 0.069 em floor at every size on
> the page. Neither was attempted here; this run spent its attempts proving the two cheap arms dead.
>
>
> The row was worked and the change was falsified, not skipped.
>
> `open:bank-statement-5-pages` fails 4 Google checks and 2 LibreOffice checks. Measured in
> LibreOffice, 115 of its 117 lines sit within 2.9 pt of the source. The whole of the row is one line:
> the running foot lands 196.11 pt above where the page draws it (source 811.41, render 615.30).
>
> The gap the page draws to that foot is 219.69 pt = 4394 twips. The engine measures the pitch
> correctly (`ROW2 pitch=219.69`), writes `beforeTw=4385`, and `fitPage()` hands it back unchanged at
> 4385 tw - the page has 4645 tw of room. `spacing()` emits 4247 tw. Then the FOOTERGAP arm calls
> `shaveLastGap(pg, 3775)` and the foot's gap becomes 472 tw.
>
> So the change tried was: the debt that arm pays is the growth the renderer actually applies
> (`cellGrowPinnedTw`), not the charge the writer makes (`cellGrowTw`). On this page the engine prints
> `pinned=0` against `grow=3775`, so the debt is zero and the shave should not fire.
>
> It worked exactly as designed on the secondary renderer: 44_header_footer cleared, 45/47 -> 46/47,
> the foot moved from 196.11 pt out to 10.9 pt out, and two documents improved with three neutral and
> none worse on the LibreOffice leg.
>
> Then Google answered. bank-statement-5-pages went from 5 pages to 6 - `page_count_refused` - and
> table-across-page-break-repeated-header from 3 to 4. Restoring the gap puts the page over the sheet.
>
> That is the diagnosis, and it is the opposite of the one the row was carrying: **the FOOTERGAP arm is
> right.** Giving up the foot's gap is what keeps the page at its source page count. The defect is that
> `cellGrowPinnedTw` reads 0 on a page where Google demonstrably applies about 189 pt of table growth -
> it is being measured as if the renderer were LibreOffice, which absorbs the `atLeast` slack into the
> row while Google lays its own line box.
>
> Nothing landed because landing it would have traded a scored check on the secondary renderer for a
> refusal on the primary one, and Google is primary.
>
> Accounts share 12% of their significant words - a different account (the cut is 50%).

Accounts share 27% of their significant words - a different account (the cut is 50%).

## The txt

| | |
|:--|:--|
| Measured | **2026-12-22 22:44** |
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
| Slot window | 22:21 → running · 28 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 71 |
| Longest silence | **9.9 min** — from 22:30:04, after `corpus-slice: 42 of 42 converted` |
| Silences over 2 min | 3 |
| Time with no tool call | **16 min of 27 = 58%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **12 min** | `##########` |
| build - compiling the engine | **4 min** | `####` |
| fix - diagnose and change the engine | **3 min** | `###` |
| measure or build - a conversion, screen or compile writes no beacon | **6 min** | `#####` |
## Best results this round

| Document | Before | After | Change | Google, every applicable check |
|:--|--:|--:|--:|:--|
| `415_inline_images` | 89.04 | 0.00 | -89.04 | 41/42, failing 18_displacement |
| `checkbox-acroform-08` | 59.75 | 0.32 | -59.43 | 40/42, failing 18_displacement, 51_field_values |
| `601_fillable_admission_form` | 52.39 | 0.00 | -52.39 | 39/42, failing 18_displacement, 23_line_pitch |
| `one-page-rotated-180-degrees` | 81.64 | 43.32 | -38.32 | 42/47, failing 18_displacement, 43_within_10pt_x |
| `411_nested_xobject_transforms` | 31.05 | 0.00 | -31.05 | 39/42, failing 04_chars_missing, 17_matched_runs |

## Next run

**Live stage now: B - the pending list.** Google refused 0, LibreOffice refused 0 of 244, pending 177. Read from the store by this report, not from HANDOFF.

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 177 item(s) you can close - run pending.py and take them in its order before the class below. READ FIRST: FINDINGS/22DEC-THE-ROW-IS-A-FOOTER-AT-180PT-PLUS-A-DROPPED-TOP-GAP-PLUS-035PT-A-LINE-22DEC-fixer.md. Row 1 (open:balance-sheet-and-profit-loss) is now attempt 3 of 3 and its three mechanisms are separated and measured: the foot band is -180 pt (the FOOTERGAP shave, refuted as a standalone arm on 22 Dec), page 2 starts 40 pt high (the dropped page-top gap), and both pages' pitch is 0.35 pt per line loose. Line counts are IDENTICAL (173 vs 173) so this is not a flow-length defect. Pay them in the order pitch -> top gap -> foot; the pitch term is measurable on one document in one Drive round trip with gcheck --tag <new> --suffix <new> --keep, so do not spend a corpus conversion before it moves the exported PDF's per-line dy.

> **1 item(s) parked** — each carries what was tried and what would re-open it; see the top of `HANDOFF.md`.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*

  written to tools/p2w-bench/REPORT.md - commit it, so the report survives the run

## Stage, and the two counts that decide it

**STAGE B.** Refusals are zero on both renderers, so Stage A is complete and the pending list is the work:

    refusals, Google       0 of 244
    refusals, LibreOffice  0 of 244

The Google clean count is 21, and it is **0 measured on THIS engine + 21 carried from older engines**.

## Patches in hand and what landed

| change | state |
|---|---|
| `variant-convert.py`: a dash-prefixed argv[1] is help, never an output directory | **LANDED** |
| `-Dp2w.anchorkeep=0` (row 1) | refuted - document.xml byte-identical |
| `-Dp2w.lineRule=auto` (row 1) | refuted - LO 1.6 pt -> 13.4 pt worse |
| `autoEm` 1.15/1.18/1.20 (row 1) | refuted - monotone away from zero |

## Rows closed

**0.** No document became newly clean this run. Three arms were spent and all are dead.

## What remains, and what this run established

**177 pending rows** in `pending.py`'s order. The substantive result is that rows 1 and 2
(`364_event_ticket`, `401_trifold_brochure`) are **one class, not two**: both are built entirely from
hairline `lineRule="exact"` flow paragraphs, LibreOffice is correct to <=1.6 pt on both, and Google
accumulates 74.9-85.9 pt median down the page. A single construct fix reaches both plus the rest of
the class. The four cheap levers are now measured and spent, and the remaining fix - changing what
gets anchored - is written up in `BLOCKERS.md`.

## Subagents - two deployed

The first was sent to read the measurement lag and found nothing: its sandbox had no copy of the repo
and I had not passed the files. The second, given the four Google tools, answered it precisely: the
split compares a record's `engine` field to `_engine_now()` (`gverify.py:1423-1426`); `--plan 0
--restamp` only empties the done-set (`gverify.py:456`); only `gcheck.py` writes a verdict and it needs
a Drive export (`gcheck.py:150` -> `gverify.py:815-816`); making the 21 real costs 84 Drive calls
(~2-3 min at `--jobs 4`), and the zero-Drive `--collect` shortcut would stamp the tree engine onto
older bytes - the misattribution `gcheck.py:104-117` exists to prevent.

## Checks

    regress.py --check    PASS - nothing worse in docx or txt, table matches this engine
    selfcheck.py --save   EXIT 0
    push                  e12c8b3e3, d25b2d170, d1ca3afe0, efc0680de on origin/main
