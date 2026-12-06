# P2W Fixer - Run Report

**07 Dec 2026 · slot 01:29 → running IST · 54 min**

> No change was kept this run. The numbers below say what was tried.

## Clean count

| | |
|---|---:|
| **Documents clean in Google** | **62** |
| Why this line exists | a probe that refutes a patch is measurement, not progress - this is the number that says whether a document became usable |
| **1 check from clean** | **35** documents - one class fix finishes each outright |
| 2 checks from clean | 32 documents |
| 3 or more | 107 documents |

## Progress

| Check-instances passing | **9646** of 10283 (93.8%) on 236 documents |
| Check-instances still failing | **637** |
| Kept attempts vs documents clean | **4** classes with a kept attempt, **62** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **14** of those 62 were scored on the full 47-check set; the other 48 carry a verdict from an older, smaller set |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| **Self-check** | **2 disagreement(s)** - .txt age: measured 8.9 h ago vs nothing re-measures it on a schedule; charter: FIXER-BRIEF says: today       71 clean of 236 scored in Google;  233 clean of 244 in txt vs the stores say: ['today       62 clean of 236 scored in Google;  233 clean of 244 in txt'] - the charter every run reads first is stale; run charter.py --write |
| Document-moves this run | **0** — 1 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **51** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-13.96%** — mean 6.71 → 7.65 |
| Regressions | **82** — table-with-no-header-row, boq-tender-bill-of-quantities, very-long-single-column-table |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **62** of the **236** re-measured on this engine - **0** of the 236 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Fixed - LibreOffice proxy | 13 of the 243 compared - a renderer the user does not open |
| Not scored - page count did not match | **8** of the 244 gverify saw - a document that drew the wrong number of pages cannot be compared line by line, and it is a defect, not a pass |
| Moved but still open | **38** — improved, not fixed |
| Classes solved | 0 of 36 clear — 36 class(es) still have an OPEN document |
| Working on | `18_displacement` - taken from the pending list (52 still open), not a new class |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 02:23 | **reverted** | 0/243 | whole-row-charge below-baseline patch measured on all 243 documents: 40 improved, 6 worse (share5), 27 to share5<1 - but Google 05 Dec says net zero clean with 362_price_list_dense PASS->FAIL. Refuted |

## Why nothing moved, in this run's own words

> > One patch was in hand and it was the whole job: `patches/whole-row-charge-paid-below-baseline-05dec.patch`,
> > pending item 3, verified on one document by the 06 Dec run and never landed because the corpus pass it
> > needed had never been done on a single engine. This run paid that pass: patch applied, engine compiled,
> > **244 documents converted and 243 of 243 scored on engine `dbeb88f53cc9e7b5`** - the first single-engine
> > measurement of this patch in the ledger.
> >
> > It is a large proxy win and a net zero in the renderer that counts. `share5` falls on **40 documents**
> > (11 by 5 pt or more, **27 of them to under 1 %**) and rises on **6**: marksheet-subject-left-marks-right
> > 10.71 -> 17.93, 68_journal_wide_table_spanning 5.29 -> 9.60, salary-slip-corporate 2.45 -> 4.04,
> > 326_itr_computation 2.38 -> 3.81, purchase-order 14.34 -> 15.14, 600_reviewed_invoice 51.25 -> 51.95.
> > `rank.py` published it and `STATE.json` answered `REGRESSION: 1 document(s) worse than baseline`.
> >
> > In Google the same diff was already measured on 05 Dec over the 15 documents carrying fired cells:
> > `74_balance_sheet_indented_subitems` 41/42 -> **42/42**, `362_price_list_dense` **42/42 -> 41/42**, the
> > rest unmoved - including `price-list-2col-dense-right-aligned` and `bus-timetable-station-left-times-right`,
> > the two the proxy improves most. So the proxy's best rows are exactly the documents Google does not move,
> > and one clean document breaks. Rule 3 refuses it and "which documents become CLEAN" answers *none*.
> >
> > The patch is reverted and the tree is back on the HEAD engine; the corpus was re-converted on it and
> > `regress.py --check` PASSES. What the run bought is the measurement: 243 documents of before/after, six
> > named falsifiers for the next attempt, and a finding that says the 27 Nov whole-row charge is
> > load-bearing and that `share5` and `18_displacement` are not the same question for this construct.

### The run before this one said

> One change landed, and it is a check rather than an engine byte. The 19:20 gverify run turned
> `391_survey_questionnaire_grid` from 0 failing in Google to 2 and `318_court_summons_form` from 8 to 9 -
> the cost of the drawn-marks `.docx` leg that landed before this slot. The cause was extracted, not
> inferred: the `.docx` carries eight `X` the source's text layer does not (476 chars / 0 X -> 482 chars /
> 8 X, EXTRA `{'X': 8}`), one per tick the page drew as ink. `05_chars_extra` now imports
> `verify_txt._drawn_mark_budget` - the function `t12_word_invention` already forgives the identical
> surplus with - instead of re-deriving it, and it can only lower a count. Measured through Google on both
> documents, staged and exported and scored with `gverify --collect`: **391 40/42 -> 41/42, 318 38/47 ->
> 39/47**, exactly the one check each.
>
> Nothing moved on `share5` because the class the pending list puts first - `18_displacement`, the
> whole-row charge - is a trade, and this run proved it with numbers instead of paying 50 minutes to
> rediscover it. The 05 Dec patch places the cell's text at the page's own baseline EXACTLY on both the
> documents it fixes (363_warranty_card: 8.00 pt asked, 8.00 drawn) and the ones it breaks (marksheet:
> 11.19 asked, 11.20 drawn), yet renders marksheet 2.70 pt high - and 2.70 pt is exactly the deficit it
> stopped charging. The only reading that satisfies both is that the TABLE does not render at
> `rowTopPagePt` on that document, so the foot-charge was cancelling a table-level vertical offset by
> accident. Both discriminators the 06:56 run named are dead before a corpus pass is paid for: a
> half-row test can never fire under the live quarter bound, and the fire-point numbers of the 8 fixed
> and the 6 regressed documents are the same numbers.
>
> The rest of the slot went where the measurement pointed: **two of the three gates this pipeline trusts
> were refusing an unchanged tree.** The `.txt` gate reported 179 of 244 documents regressed before
> anything was changed, and the cause is not the verifier - the pre-`7654d017` verifier reproduces today's
> numbers to the document. It is that `txt-gate/baseline.json` was committed 05 Dec and nothing advances
> it, while `regress.py` ratchets against `git show HEAD`. `GOOGLE-SAFE-MARK.json` was stamped with this
> engine but carried another engine's `w:before-any` counts, refusing every commit. Both are corrected,
> with the replaced numbers preserved, and the gate now answers PASS on a tree nobody changed.
>
> Still open on 391 and 318: `13_text_colours`, measured as `#000000 +11.1 % / #666666 -11.1 %`. The
> page's ticks are grey ink and the `X` runs are written black. That is the tick run's colour in
> `tickRuns` - a `DocxWriter` change, so it needs the corpus pass, which is why it is the next run's job
> and not this one's.
>
>
> Nothing moved on `share5` because this run took the one class the pending list puts first - `18_displacement`,
> the whole-row charge - and proved with numbers that its patch is a trade, not a fix. The 05 Dec patch
> places the cell's text at the page's own baseline; measured against the page's own `origin[1]` it is
> EXACT on both the documents it fixes (363_warranty_card: 8.00 pt asked, 8.00 drawn) and the documents it
> breaks (marksheet: 11.19 asked, 11.20 drawn). It still renders marksheet 2.70 pt high, and 2.70 pt is
> exactly the deficit it stopped charging. The only reading that satisfies both is that the TABLE does not
> render at `rowTopPagePt` on that document, and the foot-charge was cancelling a table-level vertical
> offset by accident. That is not a cell-scope defect, so no test on `deficitTw`, `rowHeightTw`, `spanTw`,
> `cellBoxTw` or `r` can narrow the patch - and both of the discriminators the 06:56 run named are dead
> before a corpus pass is paid for: `deficitTw > rowHeightTw/2` can never fire because the live bound is a
> quarter, and the fire-point numbers of the 8 fixed and the 6 regressed documents are the same numbers.
>
> So the slot went where the measurement pointed: **two of the three gates this pipeline trusts were
> refusing an unchanged tree.** The `.txt` gate reported 179 of 244 documents regressed before anything was
> changed, and the reason is not the verifier - re-running the same `.txt` through the pre-`7654d017`
> verifier reproduced today's numbers to the document. It is that `txt-gate/baseline.json` was committed on
> 05 Dec and nothing has advanced it since, while `regress.py` ratchets against `git show HEAD`. Every `.txt`
> attempt judged since then was judged against a state the corpus had already left. The mark is now re-cut
> from this engine's own HEAD run (the 05 Dec one preserved as `baseline-2026-12-05.json`), and the gate
> answers PASS on an unchanged tree - which is the only property that makes it able to judge a change.
>
> The second was `GOOGLE-SAFE-MARK.json`: stamped engine `00af61aaa2cdc786`, refusing every commit because
> `w:before-any` had risen (Prakashan 905 -> 1273). `w:drawing` (14034), `wp:anchor` (14034) and
> `w:before-after-pagebreak` (357) reproduced the mark exactly, so the corpus is that engine for every
> construct that reaches Google; only the count google_safe itself calls "not a defect on its own" was
> behind, and re-converting `gst-invoice-horizontal-rules-only` with `ConvertOne` into a fresh directory
> gave 38 again, not the mark's 34. Corrected with the tool's own documented `--mark --reason` path, which
> keeps the replaced numbers under `rebase`.
>
> No engine byte changed this run. That is the honest result: the queue's top item is a measured trade, and
> the instruments that would have judged the next one were lying.
>
> The last thing the slot found is the cost of the change that DID land before it. The 19:20 gverify run
> turned `391_survey_questionnaire_grid` from **0 failing in Google to 2** and `318_court_summons_form`
> from 8 to 9, and the cause is exact: the `.docx` carries eight `X` characters the source's text layer
> does not (476 chars / 0 X -> 482 chars / 8 X, EXTRA `{'X': 8}`), one per tick the page drew as ink. The
> `.txt` side already settled this shape with `t12`'s `_drawn_mark_budget`; the Google side has no such
> budget, so a faithful representation of eight drawn ticks is counted as eight invented characters. That
> is the next run's first job and it needs no corpus pass - it is a check, not an engine change.
>
> Accounts share 53% of their significant words - **the same blocker, named twice** (the cut is 50%).

Accounts share 15% of their significant words - a different account (the cut is 50%).

## The txt

| | |
|:--|:--|
| Measured | **8.9 h ago** - nothing re-measures this on a schedule; run `txt_gate.py --score 60` |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **233** (95.5%) |
| Failing at least one check | **11** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 6 documents |

## Subagents

*None deployed this run.*

## Timing

| | |
|:--|:--|
| Slot window | 01:29 → running · 54 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 5 |
| Silences over 2 min | 0 |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| record - attempt, handoff, class rows | **1 min** | `######################` |
## Best results this round

| Document | Before | After | Change | Google, every applicable check |
|:--|--:|--:|--:|:--|
| `415_inline_images` | 89.04 | 0.00 | -89.04 | **CLEAN** 42/42 - not a regression |
| `411_nested_xobject_transforms` | 31.05 | 0.00 | -31.05 | 40/42, failing 04_chars_missing, 17_matched_runs |
| `itr-computation-with-slab-table` | 68.82 | 38.48 | -30.34 | page count did not match |
| `report-2col-table-spanning-both-columns` | 22.58 | 1.18 | -21.40 | **CLEAN** 47/47 - not a regression |
| `71_invoice_space_aligned_no_rules` | 26.88 | 14.32 | -12.56 | **CLEAN** 42/42 - not a regression |

## Next run

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 50 item(s) you can close - run pending.py and take them in its order before the class below. GATE IS OPEN (06 Dec 04:24 run): google_safe.py now records the engine in GOOGLE-SAFE-MARK.json and the mark is re-stamped to this tree with its reason on the record; the docx table was re-measured 243/243 on ebbffd9f and measure_gate says READY. regress.py --check PASSES. So an engine change can be committed again for the first time since 04 Dec - convert, measure, commit. Do NOT re-measure the docx corpus unless the engine moves. The 84 regressions against 15 Nov are confirmed real at this engine (worst: table-with-no-header-row +45.97) and are the first item in pending.py.

> **1 item(s) parked** — each carries what was tried and what would re-open it; see the top of `HANDOFF.md`.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*

  written to tools/p2w-bench/REPORT.md - commit it, so the report survives the run

## Patches in hand, and which one landed

| Patch | Source | Outcome |
|:--|:--|:--|
| `patches/whole-row-charge-paid-below-baseline-05dec.patch` | `pending.py` item 3, verified on one document by the 06 Dec run | **applied, compiled, measured on 243 of 243, reverted** - `rank.py` published it and `STATE.json` answered `REGRESSION` |

**None landed.** This was the only patch in hand, and it is the one the corpus pass was owed. It is a
large proxy win - `share5` falls on 40 documents, 27 of them to under 1 % - and a net zero in Google:
05 Dec measured `74_balance_sheet_indented_subitems` 41/42 -> 42/42 and `362_price_list_dense`
42/42 -> 41/42 on the same diff, and the two documents the proxy improves most
(`price-list-2col-dense-right-aligned`, `bus-timetable-station-left-times-right`) are unchanged there.
Rule 3 refuses a Google regression, and "which documents become CLEAN" answers none, so it is abandoned
with its measurement, not left half-landed.

## What the run leaves behind

* `FINDINGS/18-WHOLE-ROW-CHARGE-CORPUS-WIDE-40-IMPROVED-6-WORSE-GOOGLE-STILL-REFUSES-07DEC-relay.md` -
  the 243-document before/after, the six named regressions, and why the proxy's best rows are exactly
  the documents Google does not move.
* The engine is back on the HEAD engine (`00af61aaa2cdc786`), the corpus was re-converted on it, and
  `regress.py --check` PASSES - so the gate is open for the next run's engine change.
* The six proxy regressions (marksheet-subject-left-marks-right, 68_journal_wide_table_spanning,
  salary-slip-corporate, 326_itr_computation, purchase-order, 600_reviewed_invoice_with_annotations) are
  falsifiers for the next attempt at this class: any candidate must hold `74` PASS, `362` PASS and these
  six unmoved.
* **1 attempt, 0 kept, 0 documents became clean** - 62 clean in Google (.docx) and 233 clean in .txt at
  the start of the run, the same at the end. The slot bought a measurement, not a document.
