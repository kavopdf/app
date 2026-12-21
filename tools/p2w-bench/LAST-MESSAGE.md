# P2W Fixer - Run Report

**21 Dec 2026 · slot 19:30 → running IST · 33 min**


## Clean count

| | |
|---|---:|
| **Documents clean in Google** | **13** |
| Clean across **all** engines | **21** of 244 - the tree-engine number above plus 8 row(s) still carrying an older engine |
| Clean on an engine that is not in the tree | **8** - not counted above, and not this engine's number |
| **Documents clean in LibreOffice** | **63** on the engine in the tree, **70** across all engines, 0 refused |
| Why this line exists | a probe that refutes a patch is measurement, not progress - this is the number that says whether a document became usable |
| **1 check from clean** | **47** documents - one class fix finishes each outright |
| 2 checks from clean | 49 documents |
| 3 or more | 126 documents |

## Progress

| Check-instances passing | **9413** of 10262 (91.7%) on 235 documents |
| Check-instances still failing | **849** |
| Kept attempts vs documents clean | **18** classes with a kept attempt, **0** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **0** of those 0 were scored on the full 47-check set; the other 0 carry a verdict from an older, smaller set |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| **Self-check** | **2 disagreement(s)** - gverify engines: 2 engines over the 9 row(s) that are not this tree's document: 52aee07e3fb0f26f=8, bd92cc904b0c3beb=1 vs those rows are a sum across builds; 235 row(s) are the tree's document (235 by the byte proof, the rest on the engine stamp because the document is not built on this pod); subagents: 2 deployed vs no FINDINGS filename carries 5K31VNPH1E8YQABY, 4MFD8XG2QS8DCR7K - the work may be on disk under a topic name, and the next run cannot find it by id; rename it with the id first |
| Restamp proof | 155 restamped row(s): 155 carry the word/document.xml this tree builds, so each verdict is true of this engine by the byte proof OWNERSHIP.md 4b allows |
| Queued for re-measure | oldest Google verdict 2026-12-18T08:55:19 (78 h ago); gate watermark: 25 of 68 frozen row(s) still open (taken 2026-12-07 17:06) |
| Document-moves this run | **0** — 3 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **33** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-122.60%** — mean 6.71 → 14.95 |
| Regressions | **143** (a rise over 0.05 on share5) — legal-indian-court-03, product-catalogue-code-left-price-right, script-tamil-01 |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **13** of the **235** re-measured on this engine - **9** of the 244 scored are still on an older engine, and **8** of those were clean on the engine they were measured with |
| Who re-measures them | the **:20 gverify** cron, up to 60 documents a run - about **1** run(s) for the 9 outstanding. Until then "fixed" means fixed on an engine that is not this one |
| Fixed - LibreOffice proxy | 10 of the 243 compared - a renderer the user does not open |
| Moved but still open | **23** — improved, not fixed |
| Classes solved | 0 of 38 clear — 38 class(es) still have an OPEN document |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 19:57 | **reverted** | 8/61 | rowgap arm flipped on by default (rowgap.py enabled() 0->1): 61 of 244 documents' document.xml move. Measured on the LibreOffice leg, same build, flag off vs on, one measure1 run per document per arm: 8 BETTER, 28 identical, 25 WORSE - 41_coloured_headings_white_bg share5 19.72->48.33, 50_invoice_co |
| 20:02 | **reverted** | 0/5 | second approach to the same arm: does a trim value rescue the rowgap regressions? P2W_ROWGAP=1 with P2W_ROWGAP_TRIM in {0,10,20,30}, one measure1 run per document per value, on the five worst of the 25. Trim 0 is the value the arm ships. share5 trim0 -> trim10/20/30: 41_coloured_headings_white_bg 48 |
| 20:02 | **reverted** | 0/61 | third approach: can the arm be gated on a construct, so it runs only where it helps? Probed the 61 moved documents for a feature separating the 8 improved from the 25 worsened. Number of <w:tbl> in document.xml: worse median 1 (range 1-3), better median 1 (range 1-3), identical 28 median 2 - no sepa |

## Why nothing moved, in this run's own words

> Nothing moved in the clean count because the one change this run built and measured made 25
> documents worse, and the hard rule in OWNERSHIP 4d does not trade one document against another.
>
> The change was the pipeline's own live lead. `18_displacement` fails 217 of 244 documents and 47 fail
> nothing else, so it is worth more than every other class combined; `rowgap.py` was committed dormant
> with a measured win on `362_price_list_dense` and a sentence saying the only thing between it and a
> landing was a full-corpus measurement. This run did that measurement. On the LibreOffice leg, same
> build, flag off versus on, 61 documents moved: 8 better, 28 identical, 25 worse, and the worst are
> not marginal - `50_invoice_coloured_total_row` max 3.36 -> 119.52 pt. The arm's neutrality claim came
> from a 14-document panel that happened to hold the eight documents it helps.
>
> That is a real answer to a question the pipeline has carried for weeks, and it closes a route rather
> than a document. It is recorded as attempt 34 of `18_displacement` and the class is now SKIPPED.
>
> The second reason nothing moved is larger than the first and is the reason this run did not try a
> second engine change. With the arm switched on in the tree, `regress.py --check` printed PASS and
> named not one of the 25 documents the measurement proves got worse. The gate compares the stored
> verdicts against HEAD's copy of the same stores and never re-measures the tree, so a change that has
> not been written into the stores is compared against itself. The Google leg already refuses in this
> situation - the file records the 30 Nov run that PASSed while 30 new failing check-instances arrived
> - but the docx leg has no such clause.
>
> So every engine attempt this pipeline makes lands or falls on a gate that cannot see it. Landing a
> sixth engine change on top of that would have made the numbers wronger, not the documents better.
> The fix is written up, narrow and unapplied, in
> FINDINGS/21DEC-THE-ROWGAP-ARM-WORSENS-25-DOCUMENTS-AND-THE-GATE-PASSED-IT-21DEC-relay.md, and it is
> the first thing the next run should do.

## The txt

| | |
|:--|:--|
| Measured | **2026-12-21 19:31** |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **233** (95.5%) |
| Failing at least one check | **11** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 6 documents |

## Subagents

| Agent | Sent to find | Deployed | Landed | Took |
|:--|:--|--:|--:|--:|
| `5K31VNPH1E8YQABYT4G67E1NHY` |  | - | - | not recorded |
| `4MFD8XG2QS8DCR7KZZ3CRG14CG` |  | - | - | not recorded |

## Timing

| | |
|:--|:--|
| Slot window | 19:30 → running · 33 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 53 |
| Longest silence | **9.5 min** — from 19:30:53, after `relay 19:10: slot recovered from a dead 18:18 claim, corpus rebuild + ` |
| Silences over 2 min | 5 |
| Time with no tool call | **26 min of 32 = 80%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **8 min** | `######` |
| fix - diagnose and change the engine | **2 min** | `##` |
| measure or build - a conversion, screen or compile writes no beacon | **14 min** | `###########` |
| record - attempt, handoff, class rows | **1 min** | `#` |
| other - not attributed to a tool | **2 min** | `##` |

The unattributed row is 5 distinct beat(s) that matched no phase. They said:

- `heartbeat from a run that does not hold fixer: gverify: measuring final 1 document through Google`
- `fixer: dead claim cleared by a new claim - ran 18 min, last heartbeat`
- `relay 19:10: slot recovered from a dead 18:18 claim, corpus rebuild + pending row work`
## Best results this round

| Document | Before | After | Change | Google, every applicable check |
|:--|--:|--:|--:|:--|
| `415_inline_images` | 89.04 | 0.00 | -89.04 | 41/42, failing 18_displacement |
| `checkbox-acroform-08` | 59.75 | 0.32 | -59.43 | 40/42, failing 18_displacement, 51_field_values |
| `601_fillable_admission_form` | 52.39 | 0.00 | -52.39 | 39/42, failing 18_displacement, 23_line_pitch |
| `one-page-rotated-180-degrees` | 81.64 | 43.32 | -38.32 | 42/47, failing 18_displacement, 43_within_10pt_x |
| `411_nested_xobject_transforms` | 31.05 | 0.00 | -31.05 | 39/42, failing 04_chars_missing, 17_matched_runs |

## Next run

**Live stage now: B - the pending list.** Google refused 0, LibreOffice refused 0 of 244, pending 183. Read from the store by this report, not from HANDOFF.

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 183 item(s) you can close - run pending.py and take them in its order before the class below. Row 1 regression:payslip-label-left-amount-right is at 3 of 5 attempts. DO NOT build a charge: this run measured that the band needs 1640 twips (82 pt) and the engine charges 3153 (157.65 pt), and 82 pt is the model's own flow error, not the renderer's growth. Build the SOURCE ANCHOR instead - before' = sourceY - flowY for the page's last flow paragraph, refusing rather than clamping when that would exceed the sheet. The single probe that decides it is in section 6b of FINDINGS/20DEC-ROW1-PAYSLIP-THE-FOOT-BAND-IS-82PT-HIGH-AND-THE-PAGE-HAS-ROOM-20DEC-relay.md: put the anchor's computed gap in the tree's docx and render it in BOTH renderers, recording each residual beside each renderer's (rendered table bottom - flow y). If they differ by the same ~23 pt the two table bottoms do, no charge function can ever close it and the arm must be reported as a renderer split, not fitted away. Also: -Dp2w.autoEm=1.10 is now CLOSED on the Google leg (38/42, med_dy 6.5 -> 7.1) - do not spend the 185-document page-count pass on it. pending.py now deepens a shallow clone itself; the queue is 194, not 243.

> **1 item(s) parked** — each carries what was tried and what would re-open it; see the top of `HANDOFF.md`.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*

  written to tools/p2w-bench/REPORT.md - commit it, so the report survives the run

## Stage, and the two numbers that decide it

| | |
|---|---|
| **Stage** | **B - pending zero** |
| Google refused (page count) | **0** - none of the 235 rows comparable to this build is refused |
| LibreOffice refused (page count) | **0** of 244 |

Refusals are zero on both renderers, so no `[page-count]` row is takeable and the pending list is the
work. Stage A is finished and Stage C has not started.

**The two clean counts, Google first, never the LibreOffice one alone:** Google **21 of 244** pass
every check offered; LibreOffice **70 of 244**. On the engine in the tree that is Google **13** clean over those 235 rows
and LibreOffice **63 of 244** - the same corpus at two populations, and both are printed here because
quoting either alone is a number that does not describe the thing it is printed against.

## What this run did with the slot

| | |
|---|---|
| Patches in hand | **0** landed. 1 measured and reverted (the rowgap arm). No document's bytes changed. |
| Rows closed | **1** - `18_displacement`, closed by measurement at 36 attempts of 3, now SKIPPED |
| Attempts | **3** recorded: `18_displacement` attempts 34, 35, 36 - all `reverted` |
| Pending now | **183** (`pending.py`), of which 151 are closeable by a patch |
| Run duration | claimed 19:30, report 20:00 - **30 minutes** |
| Pipeline defects fixed | **2** - the stale charter (`charter.py --write`, self-check disagreements 2 -> 1) and the dead claim recovered from the 18:18 run |

**The slot was held by a dead run when this one started.** The 18:18 run claimed, made one attempt at
18:36, tried to release at 18:47, was refused by the 30-minute / 2-attempt gate, committed the message
`state: slot released` without touching `ROUND.json`, and stopped. This run recovered the claim through
`--claim-fixer`'s own dead-claim path once it aged past `CLAIM_STALE_MIN`.

**What remains.** Google is at 21 of 244 against a target of 243. 47 documents fail only
`18_displacement` and that route is now closed - it needs one that does not move a table's start gap.
The docx-leg gate hole is the first thing the next run should fix, because every engine attempt
depends on a gate that can see the change it is judging.
