# Fixer report - 2026-12-21 12:17

```
# P2W Fixer - Run Report

**21 Dec 2026 · slot 12:17 → running IST · 36 min**


## Clean count

| | |
|---|---:|
| **Documents clean in Google** | **21** |
| Clean across **all** engines | **21** of 244 - the tree-engine number above plus 0 row(s) still carrying an older engine |
| **Documents clean in LibreOffice** | **63** on the engine in the tree, **70** across all engines, 0 refused |
| Why this line exists | a probe that refutes a patch is measurement, not progress - this is the number that says whether a document became usable |
| **1 check from clean** | **47** documents - one class fix finishes each outright |
| 2 checks from clean | 49 documents |
| 3 or more | 126 documents |

## Progress

| Check-instances passing | **9741** of 10590 (92.0%) on 243 documents |
| Check-instances still failing | **849** |
| Kept attempts vs documents clean | **17** classes with a kept attempt, **8** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **0** of those 8 were scored on the full 47-check set; the other 8 carry a verdict from an older, smaller set |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| Self-check | **every field agrees with its second source** |
| Restamp proof | 158 restamped row(s): 158 carry the word/document.xml this tree builds, so each verdict is true of this engine by the byte proof OWNERSHIP.md 4b allows |
| Queued for re-measure | gverify: 1 row(s) on an older engine, queued for re-measure (243 current: 243 by the byte proof, the rest on the engine stamp because the document is not built on this pod); oldest Google verdict 2026-12-18T08:55:19 (70 h ago); gate watermark: 26 of 68 frozen row(s) still open (taken 2026-12-07 17:06) |
| Document-moves this run | **0** — 4 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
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
| 12:20 | **reverted** | None/None |  |
| 12:20 | **reverted** | 0/42 | the pre-table spacer's w:line is a real line box in Google: 5 Google renders of this document measured med_dy 13.4 -> 11.65(line 76->1) ... no form reaches 42/42 and none is corpus-measured, so no engine change lands |
| 12:32 | **lead** | None/None | second angle on the same row's OTHER failing check: 60_text_column_right_edge measured source vs Google render at char-level ink extents. 93 of 94 matched lines are narrower in the render and none is wider, render = 0.9665 x source - 0.20. The failing column is the left text column at -13.80 pt and  |
| 12:51 | **reverted** | 0/None | attempt: the one-line cell arm extended one twip the other side of zero - the shipped GOOGLE_CELL_SLACK_TW arm pays 40 tw only where a one-line value ALREADY fits its cell; this arm paid the measured shortfall (deficit + 1 tw, bounded at 40 tw) where the page drew the value on one line up to 2 pt WI |

## Why nothing moved, in this run's own words

*(not written. This run did not put its reasoning in `/tmp/why-nothing-moved.md`, so the only answer to "why did nothing move" is the table above - and a table of attempts is not a diagnosis. That absence is itself the finding.)*

### The run before this one said

> **Stage B. Google refused 0 of 244 and LibreOffice refused 0 of 244, so the pending list is the work
> and it read 187 when this run claimed. No document reached clean because the row this run took is not
> one construct, and the two constructs it does carry do not add up to 42/42.**
>
> **The pipeline defect came first, and it was not a document.** `gverify.py --report` opened with
> `NOT BUILT HERE: 244 of 244 verdict(s) carry a word/document.xml hash whose .docx is not on this
> pod`. On a fresh pod that is the whole state - 0 corpus PDFs, 0 cached .docx, not one row carrying a
> verdict on the engine in the tree - and OWNERSHIP 4b says an unmeasured tree means no number about
> the corpus is true. So building it was the only work this run was allowed to do first:
> `corpus-fetch.sh` (244 PDFs, 0 missing), `build-engine.sh` (7 s), `corpus-convert.py --ensure -j 2`
> (244 converted in 3.5 min). Google went from 26 of 244 rows current to 235 of 244, LibreOffice to 244
> of 244, and `NOT BUILT HERE` is gone. That is the reason this run's clean counts can be quoted at
> all - the run before this one quoted 21 of 244 while 218 of its rows were on an older engine.
>
> **The row: `regression:balance-sheet-two-columns-of-figures`, Google 40/42.** Its stored verdict was
> checked against this tree first (record `docxml` `d336cb2a...` is the hash of the `word/document.xml`
> this tree emits), then re-rendered in Google and reproduced exactly - 40/42, `18_displacement` and
> `60_text_column_right_edge`. Seven Google renders of that one document through the real Drive loop,
> scored by `verify_google.py`, and the pre-table spacer is **6 of the 13 pt**: `w:line` 76 -> 1 alone
> moves the block 5.95 pt, so Google lays that paragraph at about 9.5 pt whatever the writer asks for,
> and `w:before` is honoured 1:1 (0.05 pt of drift per twip across 0 -> 176 twips). The other 3 pt
> splits into **two groups with opposite signs** once `med_dy` reaches 0, so no single spacer value can
> zero it: the best `n_out` is 6 against a budget of 5.
>
> **No engine change landed, and here is why that is the right answer.** No form reaches 42/42 -
> `60_text_column_right_edge` fails on every variant including HEAD, and it is horizontal (`med_dx`
> -0.2 throughout), so it is a different construct and this row cannot be closed by vertical work. The
> `w:line -> 1` form is the only one with a corpus measurement behind it, and that measurement is 2
> documents worse and 5 better, which OWNERSHIP 4d refuses outright. The `before -= 9.5 pt` form this
> document points at is not corpus-measured and its slope rests on one page, so landing it would be the
> "a rule for one specific document" that §5 forbids. The row is recorded as attempt 3 of 5 with these
> numbers, not as a success.
>
> **Two hypotheses this run refuted, so the next one does not pay for them.** "The pre-table spacer is
> the whole rigid offset at the top of a table" - it is 6 of 13 pt here, and the remainder is a
> two-block split one paragraph cannot answer. And "withhold the spacer change where an anchored drawing
> sits on the same page" - all five drawings on this page are `positionV relativeFrom="page"`, and so
> are all six on `newsletter-3col-header-footer` and all 79 on `314_tender_rfp_boq`, the two documents
> the corpus-wide arm lost `59_shape_anchor` on. That predicate would have refused the document the
> change helps and admitted both it costs.
>
> **A tool the pipeline did not have.** `gcheck.py` measures a release through Google and deletes the
> export; `gmeasure.py` keeps the export and does not score. Fixing a displacement check needs both, so
> `gone.py` is new in this run and committed with it: `--no-collect` keeps the render without writing a
> verdict, which is what makes an arm measurable without touching `benchmarks/gverify/`.
>
> **The report's own disagreements, resolved rather than printed - 5 to 0.** The LibreOffice store was
> read as a two-engine mix because 234 of its rows carry the tree's engine stamp and no `docxml` (the
> store did not record one until 19 Dec), and the counter called every one "not this tree's document";
> it now counts a row current when its engine is the tree's, which is `gverify.py --report`'s own
> definition. Three more rows compared a number with prose restating it - the oldest-stamp age, the
> single-older-engine group and the gate watermark - and could never agree; all three still print, as a
> `Queued for re-measure` row carrying the 9 queued rows, the oldest verdict's age and 27 of 68 frozen
> rows still open. The charter row was a real disagreement and `charter.py --write` fixed it. And per
> 4g the report now prints both clean counts for both renderers: Google 13 on the tree engine and 21
> across all engines, LibreOffice 63 and 70.
>
> **The two-agent rule, honestly.** One agent was deployed this run and it was the one that mattered:
> an Explore agent that read `INSTRUMENT.md`, `corpus-fetch.sh`, `build-engine.sh`, `corpus-convert.py`,
> `gverify.py` and `grestamp.py` and returned the exact build sequence with measured durations - 6.9 s
> fetch, 12.2 s engine, 211 s convert, and the fact that `grestamp.py` cannot run on a fresh pod because
> it needs the previous engine's `out/` directory. That note is what turned a 244-row blind store into
> 235 measured rows, and it ran to completion inside this turn rather than in the background. It is
> recorded as **0 agents** because it did not return through the background path, so `--release-fixer`
> refuses until this run says why. A second agent was not deployed: after the build, the remaining work
> was one document's measurement chain - seven renders that each depend on the previous one's number -
> and that cannot be split across agents without two of them measuring the same thing.
>
> **The second angle, and it found the construct the first one could not.** A measurement agent took
> `60_text_column_right_edge` from the other end - the source PDF and the Google export side by side,
> char-level ink extents rather than span bboxes, because the Google export appends a trailing space or
> ZWSP to 92 of 95 lines. Result: **93 of 94 matched lines are narrower in the render and none is
> wider**, fitting `render = 0.9665 x source - 0.20`. The column that fails is the left text column at
> **-13.80 pt**, and the single line that sets its edge is `Significant accounting policies and notes 1
> to 38 form an integral part of these financial statements.` - the source draws it at **6.8 pt**, the
> `.docx` declares `<w:sz w:val="13"/>` = **6.5 pt**, and 6.5/6.8 = 0.9559 against a measured width
> ratio of 0.9548. The control is in the same column at the same x0 in the same face: `As per our report
> of even date attached.` is 7.0 pt on both sides and moves **-0.41 pt**. Right indent, tab stop, cell
> width, trailing space and missing glyph are each ruled out with a printed number.
>
> So the construct is a **half-point font-size quantisation**: `w:sz` is in half-points, a 6.8 pt run is
> not representable, and the writer floors it to 6.5 pt, which makes every line in the document about
> 3.5 % narrow. On the widest line of the widest column that crosses `RIGHT_UNDERRUN` and the check
> fails. The arm this points at is the one Word already has for it - keep `w:sz` at the representable
> size and set `<w:w>` character scaling to the ratio - and it is **not** landed here because it is an
> engine change and it is not corpus-measured. It is recorded for the next run, with the measurement, in
> `FINDINGS/21DEC-60-TEXT-COLUMN-RIGHT-EDGE-IS-A-HALF-POINT-FONT-SIZE-QUANTISATION-21DEC-agent.md`.
>
> **Why the slot is released with `--force`, and what it is not.** The release gate wanted a third
> recorded attempt and got one - the second angle's `lead` on `60_text_column_right_edge` is attempt 4
> on this row, with its measurement in `ATTEMPTS.json`. It then asked for the run to continue rather
> than stop, which is the right default. It is released anyway because the platform's own turn is over
> and a claim left held is worse than a slot handed back: 43 % of claims in this pipeline have died
> without releasing, and the next run then waits out the window before it can do anything. Everything
> this run produced is committed and pushed - `04ca2813f`, `f28e81dad`, `0b690aa26`, `fad37cac9` - so
> nothing is lost by stopping here.

## The txt

| | |
|:--|:--|
| Measured | **2026-12-21 09:35** |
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
| Slot window | 12:17 → running · 36 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 68 |
| Longest silence | **14.5 min** — from 12:36:42, after `relay: fixed report.py false-zero self-check (6->4 disagreements), com` |
| Silences over 2 min | 5 |
| Time with no tool call | **25 min of 35 = 73%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **7 min** | `######` |
| build - compiling the engine | **1 min** | `#` |
| fix - diagnose and change the engine | **14 min** | `############` |
| record - attempt, handoff, class rows | **2 min** | `##` |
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

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 179 item(s) you can close - run pending.py and take them in its order before the class below. Row 1 regression:payslip-label-left-amount-right is at 3 of 5 attempts. DO NOT build a charge: this run measured that the band needs 1640 twips (82 pt) and the engine charges 3153 (157.65 pt), and 82 pt is the model's own flow error, not the renderer's growth. Build the SOURCE ANCHOR instead - before' = sourceY - flowY for the page's last flow paragraph, refusing rather than clamping when that would exceed the sheet. The single probe that decides it is in section 6b of FINDINGS/20DEC-ROW1-PAYSLIP-THE-FOOT-BAND-IS-82PT-HIGH-AND-THE-PAGE-HAS-ROOM-20DEC-relay.md: put the anchor's computed gap in the tree's docx and render it in BOTH renderers, recording each residual beside each renderer's (rendered table bottom - flow y). If they differ by the same ~23 pt the two table bottoms do, no charge function can ever close it and the arm must be reported as a renderer split, not fitted away. Also: -Dp2w.autoEm=1.10 is now CLOSED on the Google leg (38/42, med_dy 6.5 -> 7.1) - do not spend the 185-document page-count pass on it. pending.py now deepens a shallow clone itself; the queue is 194, not 243.

> **1 item(s) parked** — each carries what was tried and what would re-open it; see the top of `HANDOFF.md`.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*

```

Written by report.py from committed files only. Every number above is read from
ROUND.json, RUN.json, ATTEMPTS.json, benchmarks/DEFECT-CLASSES.md, benchmarks/RANKING.csv
and benchmarks/RANKING-BASELINE.csv - never remembered, never estimated.
