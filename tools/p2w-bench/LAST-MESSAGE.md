# P2W Fixer - Run Report

**04 Dec 2026 · slot 13:55 → running IST · 25 min**

> No change was kept this run. The numbers below say what was tried.

## Clean count

| | |
|---|---:|
| **Documents clean in Google** | **53** |
| Why this line exists | a probe that refutes a patch is measurement, not progress - this is the number that says whether a document became usable |
| **1 check from clean** | **34** documents - one class fix finishes each outright |
| 2 checks from clean | 27 documents |
| 3 or more | 73 documents |

## Progress

| Check-instances passing | **9648** of 10283 (93.8%) on 236 documents |
| Check-instances still failing | **635** |
| Kept attempts vs documents clean | **7** classes with a kept attempt, **53** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **10** of those 53 were scored on the full 47-check set; the other 43 carry a verdict from an older, smaller set |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| **Self-check** | **3 disagreement(s)** - attempts: RUN.json counter 2 vs ATTEMPTS.json history 1; .txt age: measured 8.6 h ago vs nothing re-measures it on a schedule; charter: FIXER-BRIEF says: today       52 clean of 186 scored in Google;  220 clean of 236 in txt vs the stores say: ['today       53 clean of 187 scored in Google;  220 clean of 236 in txt'] - the charter every run reads first is stale; run charter.py --write |
| Document-moves this run | **0** — 2 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **43** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-13.44%** — mean 6.71 → 7.62 |
| Regressions | **82** — table-with-no-header-row, boq-tender-bill-of-quantities, very-long-single-column-table |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **67** of the **236** re-measured on this engine - **0** of the 236 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Fixed - LibreOffice proxy | 13 of the 243 compared - a renderer the user does not open |
| Not scored - page count did not match | **8** of the 244 gverify saw - a document that drew the wrong number of pages cannot be compared line by line, and it is a defect, not a pass |
| Moved but still open | **30** — improved, not fixed |
| Classes solved | 0 of 37 clear — 37 class(es) still have an OPEN document |
| Working on | `18_displacement` - taken from the pending list (67 still open), not a new class |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 14:18 | **lead** | 0/None | measured the laid-height law exactly on four tables (laid_pt = (round(declared/0.75)+1)*0.75) and swept the declaration on 320 table 1 in six Google arms; the snap patch that inverts the law takes 320 |

## Why nothing moved, in this run's own words

> # Why nothing moved
>
> Nothing became clean because the mechanism I found is real and exact, and the patch it implies is
> unsafe in a way I could see in three arms and could not fix in the time left.
>
> I went at `18_displacement` — 21 of the 29 documents that fail exactly one check fail this one, and it is
> worth 52.1 clean documents. The tree's whole trHeight family is a pile of measured refutations
> (`18-ROW-RUNG-RUNGS-ARE-COARSE...`, `18-THE-DECLARED-ROW-HEIGHT-IS-NOT-THE-KNOB`,
> `18-320-IS-TWO-HAND-EDITS...`) because every attempt has been a *constant*: 10 tw here, 30 tw there.
>
> So I stopped guessing at the constant and measured the function. Sweeping the declaration on
> `320_balance_sheet_statutory` table 1 in six Google arms gave pairs of declarations with **identical**
> render pitch — 250 and 260 both lay 13.50, 280 and 290 both lay 15.00. That is a staircase, and reading
> the exported geometry of four tables on three documents gave the law exactly, four times over:
>
>     laid_pt = ( round( declared_pt / 0.75 ) + 1 ) × 0.75
>
> Google rounds the declaration to whole 96-dpi pixels and then charges one pixel. Inverting it gives the
> declaration that lays any pitch — and for `320` it gives 270 and 240, which are precisely the two hand
> edits that were already known to take that document clean.
>
> The inversion is a 12-line change and it works: `320` goes from `n_out` 54 to 9, `303`'s
> `18_displacement` from 4 to 0. It also **breaks `341_shipping_manifest`** — 194 out-runs to 302, worst
> displacement 239 pt — because a row shortened to 12.75 pt was shortened below what its own content needs,
> and my safety gate measured the wrong thing: the gap under the lowest baseline, not the content floor.
> On `303` it swaps one check for another (`59_shape_anchor` 0 → 1) as a rule moves 0.75 pt inside a table
> whose total height did not move.
>
> So the answer to "if this works, which documents become CLEAN" is: **none, yet.** `320`'s own pitch,
> 14.0 pt, is not a member of the staircase at all — the nearest are 13.5 and 14.25 — so its 16 rows carry
> an irreducible +0.25 pt each, and the 9 out-runs left are exactly that. No per-table constant finishes
> it; the lever is mixing rungs down the table, which is the shape the existing excess-budget block already
> has. That is a bounded, arithmetic piece of work now, and it is in the finding.
>
> I did not commit the patch. It is saved as `FINDINGS/18-SNAP-TO-THE-LAID-RUNG-04DEC-fixer.patch`, and the
> next run starts from an exact law instead of a twip to try.

### The run before this one said

> # Why nothing moved
>
> Nothing became clean because the mechanism I found is real and exact, and the patch it implies is
> unsafe in a way I could see in three arms and could not fix in the time left.
>
> I went at `18_displacement` — 21 of the 29 documents that fail exactly one check fail this one, and it is
> worth 52.1 clean documents. The tree's whole trHeight family is a pile of measured refutations
> (`18-ROW-RUNG-RUNGS-ARE-COARSE...`, `18-THE-DECLARED-ROW-HEIGHT-IS-NOT-THE-KNOB`,
> `18-320-IS-TWO-HAND-EDITS...`) because every attempt has been a *constant*: 10 tw here, 30 tw there.
>
> So I stopped guessing at the constant and measured the function. Sweeping the declaration on
> `320_balance_sheet_statutory` table 1 in six Google arms gave pairs of declarations with **identical**
> render pitch — 250 and 260 both lay 13.50, 280 and 290 both lay 15.00. That is a staircase, and reading
> the exported geometry of four tables on three documents gave the law exactly, four times over:
>
> laid_pt = ( round( declared_pt / 0.75 ) + 1 ) × 0.75
>
> Google rounds the declaration to whole 96-dpi pixels and then charges one pixel. Inverting it gives the
> declaration that lays any pitch — and for `320` it gives 270 and 240, which are precisely the two hand
> edits that were already known to take that document clean.
>
> The inversion is a 12-line change and it works: `320` goes from `n_out` 54 to 9, `303`'s
> `18_displacement` from 4 to 0. It also **breaks `341_shipping_manifest`** — 194 out-runs to 302, worst
> displacement 239 pt — because a row shortened to 12.75 pt was shortened below what its own content needs,
> and my safety gate measured the wrong thing: the gap under the lowest baseline, not the content floor.
> On `303` it swaps one check for another (`59_shape_anchor` 0 → 1) as a rule moves 0.75 pt inside a table
> whose total height did not move.
>
> So the answer to "if this works, which documents become CLEAN" is: **none, yet.** `320`'s own pitch,
> 14.0 pt, is not a member of the staircase at all — the nearest are 13.5 and 14.25 — so its 16 rows carry
> an irreducible +0.25 pt each, and the 9 out-runs left are exactly that. No per-table constant finishes
> it; the lever is mixing rungs down the table, which is the shape the existing excess-budget block already
> has. That is a bounded, arithmetic piece of work now, and it is in the finding.
>
> I did not commit the patch. It is saved as `FINDINGS/18-SNAP-TO-THE-LAID-RUNG-04DEC-fixer.patch`, and the
> next run starts from an exact law instead of a twip to try.
>
>
> # Why nothing moved
>
> Nothing moved because the only lever this slot could reach was refuted, and the refutation is worth more
> than the change would have been.
>
> The slot went to `18_displacement` cause A: 12 documents whose out-runs are 1.02-1.7x their own tolerance,
> where clearing one row finishes the document outright.
>
> What I found is that the failing runs are not scattered lines. They are one table ROW - every cell at one
> identical dy, on both documents I opened the `out_runs` for. `marksheet-university-consolidated` fails on
> 16 runs, all 16 in two header rows at -2.56 and -2.54 pt, and it is 0.01 pt over its own tolerance.
> `two-tables-stacked-with-no-gap` fails on 5 runs, all 5 the header row at -2.95, one run over budget.
>
> What I then refuted is the construct the XML points at. Every cell paragraph declares `w:line="10"` exact -
> 0.5 pt of line box for 7 pt text - so the baseline is carried almost entirely by `w:before`, and the
> obvious reading is "Google clamps that box and the clamp is the residual". The engine has a flag that
> answers it: `p2w.lineRule=auto` replaces the exact box with `w:line="240" auto` and pays the difference
> back into `w:before`. Measured in Google on both documents: `marksheet` goes 16 out-runs to 112, worst
> 2.56 to 4.8, median -0.6 to -3.0. `two-tables` goes 5 to 12, worst 2.95 to 4.8. Same direction, 7x and
> 2.4x. The exact box is load-bearing and must not be relaxed.
>
> So the slot ends with a measured refutation, a documented shape (whole rows, not lines), and one lead the
> next run can pick up in ten minutes: `DocxWriter.java:7103-7113` already computes `cellBaseY -
> rowTopPagePt` - exactly the 2.5-3.0 pt this residual needs - for the multi-paragraph cell path, and the
> single-paragraph path above it does not use it.
>
> I did not commit an engine change. A one-line change on the docx side stales all 244 keys and needs the
> full corpus conversion plus a 43-minute score-slice before the gate will pass, and this slot had 55
> minutes left when the refutation landed. Committing it unmeasured is the one thing the gate exists to
> refuse.
>
>
> Nothing moved because the one construct I could reach is worth exactly one document, and the rule that
> would reach it cannot be written without a render in the loop.
>
> `320_balance_sheet_statutory` is 47/47 in Google with two hand edits to the built `.docx` — its first
> table's 16 rows declared 270 tw instead of 280, its second table's 5 rows 240 instead of 260. I
> reproduced that from scratch on the engine in the tree (`ffc0602ac3221d26`), including the control: 54
> out-of-tolerance runs, median +7.2 pt, worst 16.2, 73 runs, page 1 — the same numbers the 04 Dec finding
> recorded on `6c932780c45671c4`. So the construct is real, it survives two engine moves, and it is one
> document.
>
> What it is not is a rule. The two tables need different corrections for the same defect: 0.5 pt per row
> on the 16-row table (14.0 pt pitch) and 1.0 pt per row on the 5-row table (13.0 pt pitch). The excess is
> what the renderer lays minus what we asked, and the engine cannot read that off the PDF — it is the one
> number only a render produces. Any single constant is wrong on one of the two tables, and the run that
> declares the page's own pitch instead of the rung is measurably worse on a third document (`72_bank`, 7
> out -> 23 out). So the honest landing is a two-pass engine: declare, render, measure the residual,
> declare again. That is not a patch a slot can prove; it is a construct to design.
>
> I did try the one-pass version that looked cheapest — relax the foot-room gate from 100 tw to 30 tw so
> the existing "one rung under" rule fires on this table. It works on `320` (54 -> 7 out) and it is refused
> by the next document: `303_discharge_summary` goes 46/47 -> 44/47 and loses `46_text_crossing_rule` and
> `59_shape_anchor`, because the rule moves up through the text. That gate is not a conservative default to
> tune; it is the only thing keeping this rung from buying `46_text_crossing_rule` regressions. On
> `341_shipping_manifest` the same change is inert (194 -> 194): its rows are content-bound, so the
> declaration is a floor and the number never binds. Three documents, three different answers, one
> conclusion: the rung is already the best single constant this family has, and the residual is below it.
>
> So the run lands a measurement and a refutation rather than a change: the 04 Dec "ready to implement" is
> true for the document and false for the rule, and the next run must not spend another slot re-deriving
> 320's two numbers — it must design the two-pass pass, or leave `18_displacement` alone and work the 33
> documents that fail exactly one check of a class that has a one-pass lever.
>
> Accounts share 16% of their significant words - a different account (the cut is 50%).
>
> Accounts share 24% of their significant words - a different account (the cut is 50%).

Accounts share 47% of their significant words - a different account (the cut is 50%).

## The txt

| | |
|:--|:--|
| Measured | **8.6 h ago** - nothing re-measures this on a schedule; run `txt_gate.py --score 60` |
| Scored | **236** of 244 |
| Clean - every applicable check passes | **220** (93.2%) |
| Failing at least one check | **16** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 13 documents |

## Subagents

| Agent | Sent to find | Deployed | Landed | Took |
|:--|:--|--:|--:|--:|
| `18_dA-01` | design the two-pass trHeight landing from the 18-* f | 14:20 | - | - |
| `18_dB-01` | build the cheapest-route table from DOCS-RANKING-GOO | 14:20 | - | - |

## Timing

| | |
|:--|:--|
| Slot window | 13:55 → running · 25 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 51 |
| Longest silence | **4.7 min** — from 14:03:40, after `instrument check: probe-docx on 320 control` |
| Silences over 2 min | 4 |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **5 min** | `#####` |
| build - compiling the engine | **5 min** | `#####` |
| measure or build - a conversion, screen or compile writes no beacon | **1 min** | `##` |
| report - the report and the chain | **2 min** | `##` |
| other - not attributed to a tool | **10 min** | `#########` |

The unattributed row is 4 distinct beat(s) that matched no phase. They said:

- `instrument check: probe-docx on 320 control`
- `pitch model validation on 303 and 341`
- `probing snap arm: 320 and 303`
## Best results this round

| Document | Before | After | Change |
|:--|--:|--:|--:|
| `415_inline_images` | 89.04 | 0.00 | -89.04 |
| `411_nested_xobject_transforms` | 31.05 | 0.00 | -31.05 |
| `itr-computation-with-slab-table` | 68.82 | 38.48 | -30.34 |
| `report-2col-table-spanning-both-columns` | 22.58 | 1.18 | -21.40 |
| `600_reviewed_invoice_with_annotations` | 63.08 | 51.25 | -11.83 |

## Next run

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 67 item(s) you can close - run pending.py and take them in its order before the class below. land the 18-displacement cellBaseY-rowTopPagePt lead (FINDINGS/18-CAUSE-A-IS-WHOLE-ROWS-AND-THE-LINE-BOX-IS-REFUTED-04DEC-fixer.md) - it is a bounded change on the single-paragraph cell path with two falsifiers named

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*

  written to tools/p2w-bench/REPORT.md - commit it, so the report survives the run

---

**04 Dec 2026 · slot 13:55 → running IST · 24 min**

> No change was kept this run. The numbers below say what was tried.

## Clean count

| | |
|---|---:|
| **Documents clean in Google** | **53** |
| Why this line exists | a probe that refutes a patch is measurement, not progress - this is the number that says whether a document became usable |
| **1 check from clean** | **34** documents - one class fix finishes each outright |
| 2 checks from clean | 27 documents |
| 3 or more | 73 documents |

## Progress

| Check-instances passing | **9648** of 10283 (93.8%) on 236 documents |
| Check-instances still failing | **635** |
| Kept attempts vs documents clean | **7** classes with a kept attempt, **53** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **10** of those 53 were scored on the full 47-check set; the other 43 carry a verdict from an older, smaller set |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| **Self-check** | **3 disagreement(s)** - attempts: RUN.json counter 2 vs ATTEMPTS.json history 1; .txt age: measured 8.6 h ago vs nothing re-measures it on a schedule; charter: FIXER-BRIEF says: today       52 clean of 186 scored in Google;  220 clean of 236 in txt vs the stores say: ['today       53 clean of 187 scored in Google;  220 clean of 236 in txt'] - the charter every run reads first is stale; run charter.py --write |
| Document-moves this run | **0** — 2 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **43** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-13.44%** — mean 6.71 → 7.62 |
| Regressions | **82** — table-with-no-header-row, boq-tender-bill-of-quantities, very-long-single-column-table |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **67** of the **236** re-measured on this engine - **0** of the 236 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Fixed - LibreOffice proxy | 13 of the 243 compared - a renderer the user does not open |
| Not scored - page count did not match | **8** of the 244 gverify saw - a document that drew the wrong number of pages cannot be compared line by line, and it is a defect, not a pass |
| Moved but still open | **30** — improved, not fixed |
| Classes solved | 0 of 37 clear — 37 class(es) still have an OPEN document |
| Working on | `18_displacement` - taken from the pending list (67 still open), not a new class |

**04 Dec 2026 · slot 13:55 → running IST · 23 min**

> No change was kept this run. The numbers below say what was tried.

## Clean count

| | |
|---|---:|
| **Documents clean in Google** | **53** |
| Why this line exists | a probe that refutes a patch is measurement, not progress - this is the number that says whether a document became usable |
| **1 check from clean** | **34** documents - one class fix finishes each outright |
| 2 checks from clean | 27 documents |
| 3 or more | 73 documents |

## Progress

| Check-instances passing | **9648** of 10283 (93.8%) on 236 documents |
| Check-instances still failing | **635** |
| Kept attempts vs documents clean | **7** classes with a kept attempt, **53** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **10** of those 53 were scored on the full 47-check set; the other 43 carry a verdict from an older, smaller set |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| **Self-check** | **3 disagreement(s)** - attempts: RUN.json counter 2 vs ATTEMPTS.json history 1; .txt age: measured 8.6 h ago vs nothing re-measures it on a schedule; charter: FIXER-BRIEF says: today       52 clean of 186 scored in Google;  220 clean of 236 in txt vs the stores say: ['today       53 clean of 187 scored in Google;  220 clean of 236 in txt'] - the charter every run reads first is stale; run charter.py --write |
| Document-moves this run | **0** — 2 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **43** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-13.44%** — mean 6.71 → 7.62 |
| Regressions | **82** — table-with-no-header-row, boq-tender-bill-of-quantities, very-long-single-column-table |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **67** of the **236** re-measured on this engine - **0** of the 236 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Fixed - LibreOffice proxy | 13 of the 243 compared - a renderer the user does not open |
| Not scored - page count did not match | **8** of the 244 gverify saw - a document that drew the wrong number of pages cannot be compared line by line, and it is a defect, not a pass |
| Moved but still open | **30** — improved, not fixed |
| Classes solved | 0 of 37 clear — 37 class(es) still have an OPEN document |
| Working on | `18_displacement` - taken from the pending list (1 still open), not a new class |

**Outcome: one measured lead, no document cleaned, `app/` unchanged.** `18_displacement` — the class that
holds 21 of the 29 documents failing exactly one check.

## What was found

The laid row height is not a continuous function of the declaration. It is a staircase, and the law is
exact on four tables in three documents (measured from the exported Google PDF's own geometry, via
`probe-docx.sh`):

    laid_pt = ( round( declared_pt / 0.75 ) + 1 ) × 0.75

Google rounds the declared `w:trHeight` to whole 96-dpi pixels and then charges one pixel of its own.
That single sentence explains every "one rung under" measurement in the tree, and why each of them was
right on some documents and wrong on others.

The six-arm sweep on `320_balance_sheet_statutory` table 1 shows the buckets directly — 250 and 260 lay
the same 13.50 pt, 280 and 290 lay the same 15.00 pt:

| t0 declared | laid pt | passed | n_out | med dy |
|--:|--:|:--|--:|--:|
| 240 | 12.75 | 44/47 | 66 | −11.8 |
| 250 | 13.50 | 45/47 | 62 | −6.3 |
| 260 | 13.50 | 45/47 | 62 | −6.3 |
| **270** | **14.25** | **46/47** | **7** | **+0.4** |
| 280 | 15.00 | 46/47 | 54 | +7.2 |
| 290 | 15.00 | 46/47 | 54 | +7.2 |

Inverting the law reproduces, on the engine and with no hand editing, the two edits already known to take
`320` clean (table 1 → 270 tw, table 2 → 240 tw).

## Why it was not committed

| document | control | with the snap | verdict |
|:--|:--|:--|:--|
| `320_balance_sheet_statutory` | 46/47, n_out 54 | 46/47, n_out 9 | big improvement, not clean |
| `303_discharge_summary` | 46/47, 18 n_out 4 | 46/47, 18 n_out 0, `59_shape_anchor` 0→1 | swaps a check |
| `341_shipping_manifest` | 46/47, n_out 194 | 46/47, n_out 302, worst 239 pt | much worse |

`341` is the falsifier: a row shortened to 12.75 pt was shortened below what its own content needs, and
the safety gate I wrote measures the gap under the lowest baseline rather than the content floor. A safe
landing needs the content floor re-derived in laid pixels as well — a second change on the same loop.

## What this settles

`320`'s table 1 is drawn at 14.0 pt, which is **not a member of the staircase** (13.5 and 14.25 are). Its
16 rows therefore carry an irreducible +0.25 pt each and the 9 remaining out-runs are exactly that. **No
per-table constant can finish this document**; the remaining lever is mixing rungs down the table, which
is the shape the existing `ROW_EXCESS_BUDGET_TW` block already has.

## State

| | |
|---|---:|
| Documents clean in Google | **53** |
| 1 check from clean | **34** |
| Check-instances passing | **9648** of 10283 |
| Attempts this run | 2 recorded (1 lead, 0 kept) |
| Engine | `ffc0602ac3221d26` — tree and engine identical, `measure_gate.py` READY |

Committed: `FINDINGS/18-LAID-HEIGHT-IS-THE-DECLARATION-ROUNDED-TO-PIXELS-04DEC-fixer.md` and the refused
patch as `FINDINGS/18-SNAP-TO-THE-LAID-RUNG-04DEC-fixer.patch`. Nothing under `app/` changed, so no
regression is possible from this run; `regress.py --check` was started twice and exceeded the 280 s call
ceiling both times (it rebuilds the corpus at 240 s a slice) — the gate was not what refused this run.

## The two agents

Both were deployed in the first ten minutes with a real problem each, and **both came back empty for the
same reason: a sub-agent starts in its own sandbox with no clone, no corpus and no `FINDINGS/`.** Their
`/scratch/work/CS` did not exist. Neither invented a path or a table, which is the right behaviour; the
mistake was mine in not passing `files=`. A tarball of the ten `18-*` findings plus `DocxWriter.java` is
the shape that works, and it is written up in `FINDINGS/AGENTS-GET-NO-REPO-AND-NO-CORPUS-04DEC-fixer.md`.
