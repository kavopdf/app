# FIXER RUN - 22 Dec 2026 · slot 21:17 → running IST

## STAGE

**Stage B - the pending list.** Both refusal counts read 0 at the start and 0 at the end, so Stage A is
closed and the queue is the work: Google refused **0 of 244**, LibreOffice refused **0 of 244**,
pending **180**.

Everything below the line is report.py's own output, unaltered.

---

# Fixer report - 2026-12-22 21:17

```
# P2W Fixer - Run Report

**22 Dec 2026 · slot 21:17 → running IST · 50 min**


## Clean count

| | |
|---|---:|
| **Documents clean in Google** | **21** |
| Clean across **all** engines | **21** of 244 - the tree-engine number above plus 0 row(s) still carrying an older engine |
| **Documents clean in LibreOffice** | **70** on the engine in the tree, **70** across all engines, 0 refused |
| Why this line exists | a probe that refutes a patch is measurement, not progress - this is the number that says whether a document became usable |
| **1 check from clean** | **47** documents - one class fix finishes each outright |
| 2 checks from clean | 49 documents |
| 3 or more | 126 documents |

## Progress

| Check-instances passing | **9741** of 10590 (92.0%) on 243 documents |
| Check-instances still failing | **849** |
| Kept attempts vs documents clean | **18** classes with a kept attempt, **0** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **0** of those 0 were scored on the full 47-check set; the other 0 carry a verdict from an older, smaller set |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| **Self-check** | **2 disagreement(s)** - subagents: 2 deployed vs no FINDINGS filename carries 44_hA-01 - the work may be on disk under a topic name, and the next run cannot find it by id; rename it with the id first; charter: FIXER-BRIEF says: today       0 clean of 30 scored in Google;  233 clean of 244 in txt vs the stores say: ['today       0 clean of 31 scored in Google;  233 clean of 244 in txt'] - the charter every run reads first is stale; run charter.py --write |
| Restamp proof | 153 restamped row(s): 153 carry the word/document.xml this tree builds, so each verdict is true of this engine by the byte proof OWNERSHIP.md 4b allows |
| Queued for re-measure | gverify: 1 row(s) on an older engine, queued for re-measure (243 current: 243 by the byte proof, the rest on the engine stamp because the document is not built on this pod); oldest Google verdict 2026-12-18T08:55:19 (104 h ago); gate watermark: 21 of 68 frozen row(s) still open (taken 2026-12-07 17:06) |
| Document-moves this run | **0** — 1 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **33** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-122.60%** — mean 6.71 → 14.95 |
| Regressions | **143** (a rise over 0.05 on share5) — legal-indian-court-03, product-catalogue-code-left-price-right, script-tamil-01 |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **21** of the **243** re-measured on this engine - **1** of the 244 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Who re-measures them | the **:20 gverify** cron, up to 60 documents a run - about **1** run(s) for the 1 outstanding. Until then "fixed" means fixed on an engine that is not this one |
| Fixed - LibreOffice proxy | 10 of the 243 compared - a renderer the user does not open |
| Moved but still open | **23** — improved, not fixed |
| Classes solved | 0 of 38 clear — 38 class(es) still have an OPEN document |
| The rotation says | `18_displacement` - the run chose `-` by hand instead |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 21:54 | **reverted** | 0/None | Pinned-debt scope on the FOOTERGAP arm. LO 45->46 (44_header_footer cleared) on bank-statement-5-pages and on table-across-page-break-repeated-header, neutral on 3 more. But Google: bank-statement-5-pages 5->6 pages REFUSED, table-across-page-break-repeated-header 3->4 REFUSED. A new refusal on the  |

## Why nothing moved, in this run's own words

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

## The txt

| | |
|:--|:--|
| Measured | **2026-12-22 22:01** |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **233** (95.5%) |
| Failing at least one check | **11** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 6 documents |

## Subagents

| Agent | Sent to find | Deployed | Landed | Took |
|:--|:--|--:|--:|--:|
| `44_hA-01` | is the check a true positive on bank-statement-5-pag | 22:03 | 22:03 | not recorded |
| `18_dB-01` | which term inside fitPage turns a 4385-tw gap into 4 | 22:03 | 22:03 | not recorded |

## Timing

| | |
|:--|:--|
| Slot window | 21:17 → running · 50 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 57 |
| Longest silence | **33.9 min** — from 21:20:00, after `pending.py: reading the pending gate` |
| Silences over 2 min | 3 |
| Time with no tool call | **42 min of 49 = 85%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **6 min** | `###` |
| fix - diagnose and change the engine | **33 min** | `################` |
| measure or build - a conversion, screen or compile writes no beacon | **5 min** | `###` |
## Best results this round

| Document | Before | After | Change | Google, every applicable check |
|:--|--:|--:|--:|:--|
| `415_inline_images` | 89.04 | 0.00 | -89.04 | 41/42, failing 18_displacement |
| `checkbox-acroform-08` | 59.75 | 0.32 | -59.43 | 40/42, failing 18_displacement, 51_field_values |
| `601_fillable_admission_form` | 52.39 | 0.00 | -52.39 | 39/42, failing 18_displacement, 23_line_pitch |
| `one-page-rotated-180-degrees` | 81.64 | 43.32 | -38.32 | 42/47, failing 18_displacement, 43_within_10pt_x |
| `411_nested_xobject_transforms` | 31.05 | 0.00 | -31.05 | 39/42, failing 04_chars_missing, 17_matched_runs |

## Next run

**Live stage now: B - the pending list.** Google refused 0, LibreOffice refused 0 of 244, pending 179. Read from the store by this report, not from HANDOFF.

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 179 item(s) you can close - run pending.py and take them in its order before the class below. READ FIRST: FINDINGS/22DEC-THE-ROW-IS-A-FOOTER-AT-180PT-PLUS-A-DROPPED-TOP-GAP-PLUS-035PT-A-LINE-22DEC-fixer.md. Row 1 (open:balance-sheet-and-profit-loss) is now attempt 3 of 3 and its three mechanisms are separated and measured: the foot band is -180 pt (the FOOTERGAP shave, refuted as a standalone arm on 22 Dec), page 2 starts 40 pt high (the dropped page-top gap), and both pages' pitch is 0.35 pt per line loose. Line counts are IDENTICAL (173 vs 173) so this is not a flow-length defect. Pay them in the order pitch -> top gap -> foot; the pitch term is measurable on one document in one Drive round trip with gcheck --tag <new> --suffix <new> --keep, so do not spend a corpus conversion before it moves the exported PDF's per-line dy.

> **1 item(s) parked** — each carries what was tried and what would re-open it; see the top of `HANDOFF.md`.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*

```

Written by report.py from committed files only. Every number above is read from
ROUND.json, RUN.json, ATTEMPTS.json, benchmarks/DEFECT-CLASSES.md, benchmarks/RANKING.csv
and benchmarks/RANKING-BASELINE.csv - never remembered, never estimated.

---

## WHAT I WORKED

Queue row 1, `open:bank-statement-5-pages`, attempt **1 of 3**, recorded `reverted`.

| | before | after |
|---|---|---|
| LO, bank-statement-5-pages | 45/47, failing 18_displacement + 44_header_footer | **46/47**, failing 18 only |
| LO, table-across-page-break-repeated-header | 45/47, failing 18 + 44 | **46/47**, failing 18 only |
| LO, 3 other moved documents | 45 / 43 / 43 | 45 / 43 / 43 - neutral |
| **Google, bank-statement-5-pages** | **ok, 5 pages** | **page_count_refused, 6 pages** |
| **Google, table-across-page-break-repeated-header** | **ok, 3 pages** | **page_count_refused, 4 pages** |

**A patch in hand: one. It did not land, and that is a finding, not a success.**

It cleared the scored check on the secondary renderer and added a refusal on the primary one, so it was
reverted in full. `regress.py --check` PASS after the revert; the engine in the tree is
`bd92cc904b0c3beb`, unchanged, and the corpus was reconverted 244 of 244 on it.

What it measured: 115 of that document's 117 lines are within 2.9 pt of the source. The running foot is
**196.11 pt** high. The page draws a **219.69 pt** gap to it; the engine measures the pitch correctly,
`fitPage()` returns the 4385-tw gap unchanged, `spacing()` emits 4247 tw, and the FOOTERGAP arm's
`shaveLastGap(3775)` takes it to **472 tw**.

## THE ROW IS THE 35.2 pt, AND THE SHAVE CANNOT FIX IT

The falsified build's Google export is kept (6 pages). It is decisive:

| | measured |
|---|---:|
| LO, last body line | 588.8 |
| **Google, last body line** | **624.0** |
| **Google's table growth vs the source** | **35.2 pt** |
| the arm's charge `cellGrowTw` | 188.75 pt (3775 tw) |
| `cellGrowPinnedTw` | 0 |

The foot is drawn at 811.41, so the gap is 187.4 pt plus a line box against a 841.89 pt sheet: the body
must end near 629 and it ends at **624 - five points short**. The band floor is 757.7 and
`18_displacement`'s tolerance on a 6.4 pt run is 4.48 pt, so there is **no foot position that clears
both 44 and 18 on this page**. A shave of 3775 tw refused the page; a shave of zero refused it too.

**So the arm is right, and no value of the shave clears this row.** The subject is the 35.2 pt: Google
lays this 25-row table taller than the source, 25 cell paragraphs written `w:trHeight w:val="360"
w:hRule="atLeast"` against an 18.4 pt source row pitch, where `googleLineExcessTw` charges 151 tw per
cell paragraph against a measured 1.4 pt per row. `cellGrowTw` and `cellGrowPinnedTw` are both wrong
about it by an order of magnitude in opposite directions, so neither can be a dose.

Attempt 2 attacks the table's Google line box, not the shave.

## SUB-AGENTS: 2, AND WHAT EACH FOUND

1. `44_hA-01` - is 44_header_footer a true positive here? **Yes.** It read the check's deciding lines
   and the source PDF's margin bands itself: the source carries 9 header lines (y 45.60-81.57) and 2
   footer lines (y 811.41) repeated on all 5 pages, and the check's rule picks up exactly that. It also
   reproduced the miss independently - 10 of 55 band lines, the two foot lines per page, 196.1 pt high.
2. `18_dB-01` - which term inside `fitPage()` turns a 4385-tw gap into 472? **None of them.** It
   instrumented `fitPage()` and printed every input: 4385 in, 4385 out, room 4645. The reduction is
   `spacing()`'s box term plus the FOOTERGAP arm's `shaveLastGap(3775)`. It also found that
   `-Dp2w.noshave=1` does not gate that arm. This corrected my own reading and is why the finding names
   the right function.

## MEASUREMENT HEALTH

| | |
|---|---|
| Engine in the tree | `bd92cc904b0c3beb` - the same engine the run started on |
| Google leg measured this run | 5 documents through Drive, release `fixer-22dec-pinned-debt`, suffix `pd1` |
| LibreOffice leg measured this run | 5 documents |
| Self-check | 20 tools BROKEN, **0 newly broken**; no `tools/**.py` was modified, so the revert leg has nothing to undo |
| `regress.py --check` | **PASS** |

## WHAT REMAINS

180 pending rows. Row 1 is still row 1 with two attempts left, and the next attempt has a measured
target: the 35.2 pt by which Google lays this table taller than the source.

Full evidence: `FINDINGS/22DEC-THE-FOOTERGAP-ARM-IS-RIGHT-AND-THE-PINNED-GROWTH-IS-THE-BROKEN-INSTRUMENT-22DEC-fixer.md`.
