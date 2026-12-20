# Fixer report - 2026-12-20 05:23

```
# P2W Fixer - Run Report

**20 Dec 2026 · slot 05:23 → running IST · 11 min**


## Clean count

| | |
|---|---:|
| **Documents clean in Google** | **13** |
| Why this line exists | a probe that refutes a patch is measurement, not progress - this is the number that says whether a document became usable |
| **1 check from clean** | **49** documents - one class fix finishes each outright |
| 2 checks from clean | 46 documents |
| 3 or more | 136 documents |

## Progress

| Check-instances passing | **9759** of 10638 (91.7%) on 244 documents |
| Check-instances still failing | **879** |
| Kept attempts vs documents clean | **17** classes with a kept attempt, **13** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **0** of those 13 were scored on the full 47-check set; the other 13 carry a verdict from an older, smaller set |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| **Self-check** | **6 disagreement(s)** - gverify-lo engines: 1 engine over the 233 row(s) that are not this tree's document vs 11 row(s) are the tree's document and were measured for it; restamped rows: 211 rows carry restamp_at vs those verdicts are inherited, not measured on the engine in the tree; oldest Google stamp: 2026-12-18T08:55:19 (39 h ago) vs the oldest verdict in the store is a day or more old |
| Document-moves this run | **0** — 2 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **37** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-122.57%** — mean 6.71 → 14.94 |
| Regressions | **143** (a rise over 0.05 on share5) — legal-indian-court-03, product-catalogue-code-left-price-right, script-tamil-01 |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **13** of the **244** re-measured on this engine - **0** of the 244 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Fixed - LibreOffice proxy | 10 of the 243 compared - a renderer the user does not open |
| Moved but still open | **27** — improved, not fixed |
| Classes solved | 0 of 39 clear — 39 class(es) still have an OPEN document |
| The rotation says | `18_displacement` - the run chose `regression:payslip-label-left-amount-right` by hand instead |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 05:28 | **reverted** | 0/38 | -Dp2w.autoEm=1.10 measured on the GOOGLE leg for the first time (the 02:44 attempt could not: 'the corpus Google page count is unverified this run'). probe-docx.sh on the built bytes: Google 38/42 unc |
| 05:29 | **reverted** | 0/38 | A DIFFERENT APPROACH: gate the pinned-only auto rewrite behind -Dp2w.pinnedrewrite=0, so a page whose FLOW already fits is written on the exact model instead of being re-laid in the auto construct. Pr |

## Why nothing moved, in this run's own words

> Nothing moved on the clean count, and the reason is a number rather than a shortage of arms.
>
> Row 1 is `regression:payslip-label-left-amount-right`. Its whole Google defect is one rigid vertical
> offset, and it is not the table: the foot band (two runs, `This is a system generated pay slip and `
> and `NPI/PAY/2026/09/0447`) sits 84.06 pt above where the source drew it in Google and 107.08 pt
> above it in LibreOffice, while every table run is within 19.01 pt. The emitted `.docx` writes that
> paragraph with `w:before="0"`, so its gap is zero and it is placed by the flow directly under the
> table. `-Dp2w.debugFlow=1` says the page carries `cellGrowPinnedTw = 3153` and the shave paid 0.
>
> I measured what the band actually needs, as bytes, in Google: adding 50 pt moves it down exactly
> 50 pt (predicted -34.06, measured -34.10); adding 82 pt - 1640 twips - brings it inside tolerance and
> the page stays ONE page. So the gap the page needs is 82 pt and the engine charges 157.65 pt.
>
> That ratio is why no arm lands. Paying the charge in full puts the band 75 pt too LOW; paying it
> nothing puts it 82 pt too HIGH. `-Dp2w.autoEm=1.10` was measured on the Google leg for the first time
> this run and is a Google no-op (38/42, same four failures, med_dy 6.5 -> 7.1) while it is a large
> LibreOffice-proxy win (share5 9.27 -> 5.52) - and Google is primary, so the 185-document page-count
> pass that arm would need buys nothing on the renderer the user opens. `-Dp2w.pinnedrewrite=0` is the
> best LO number any arm has produced on this row (share5 4.44) and it takes Google from 1 page to 2
> and 38/42 to 33/42 - a Stage A refusal, refused on the spot.
>
> What the two together say is the actual finding: the model's own flow sum places the table's bottom
> 82 pt above where the source drew it, and the renderer draws the table at the source's height. The
> engine's growth charge is compensating for the wrong quantity. The arm is therefore not a charge at
> all - it is to place the band at the source's own y, which the converter already holds for every text
> run. I wrote a slack-bounded version of that first and an independent check killed it: the model's
> own slack is 148 twips, so the bound would have refused the fix that is measured to work.
>
> I did not build the anchor arm, because it changes the bytes of every table page and the proof it
> needs is a corpus pass I could not start and finish honestly in this slot. What I could do was make
> the next run's first move a single probe instead of a fifth guess, and fix the tool that told me the
> wrong size of the queue.

### The run before this one said

> **Stage B, and both refusal counts are zero.** `gverify.py --report` this turn: Google refused 0 of
> 244, LibreOffice refused 0 of 244. Clean side by side, Google first: **Google 13 of 244** pass every
> check offered, **LibreOffice 62 of 244**. All 244 pairs on both halves are measured on the engine in
> the tree, so neither number is a sum over two engines. `pending.py` prints **194 rows** - 86
> regression, 83 open, 11 defect-group-big, 9 defect-group, 3 agent, 2 defect-group-closed - and row 1
> was `regression:mutual-fund-statement`.
>
> The :50 run's heartbeat was 64.6 min old against `CLAIM_STALE_MIN["fixer"] = 45`, so the slot was
> force-released with the reason recorded and then claimed at 04:16. The pod was warm - 244 PDFs, the
> JDK, the compiled engine, 244 converted documents - so the run had time to measure instead of to set
> up.
>
> Row 1 is where it spent it, and the row is now at **5 attempts of 5**, so `pending.py` will not list
> it again until `skip.py --reset`. What the row actually is: `share10` at 0.03 with `max` at 5.76 pt
> is not scattered damage, it is **one rigid offset** sitting just past the 5 px threshold. The 15 Nov
> baseline decays smoothly (33.32 -> 11.87), which is scattered error, and scores 12.05. **The current
> document is geometrically tighter than the baseline and scores worse**, because share5's threshold
> lands in the middle of a uniform shift. That is why no engine change aimed at `share5` in general can
> pay this row down.
>
> Three arms were refuted and one is a lead. The lead is `p2w.autoEm`: the first line's box is
> `AUTO_LINE_EM x size x 20` and the writer places `before' = before + line - box`, so lowering the
> constant moves the line down. At 1.00 the document scores **12.88** against 19.50 - exactly the
> baseline's level. It is not landed because it is one global constant on every auto-branch document,
> and a single-document dose is not a general rule: it needs a 244-document conversion fitted against
> `gverify` `med_dy` and a passing `regress.py --check`. `pitchinline=1` was measured and refused at
> 39.26, strictly worse on every threshold. The corpus-wide offset change was tested on the data before
> the engine and refused there too - it would move 244 documents to fix one.
>
> No engine change was committed, and that is the correct outcome rather than a failure: an unmeasured
> engine change is exactly what `OWNERSHIP.md` 4b forbids, so `regress.py --check` passes because there
> is nothing to check. Three commits were pushed - the finding with its measurements, the attempt
> record, and this message.
>
> **The one thing worth doing next.** `RANKING-BASELINE.csv` has no `renderer` column at all - it stops
> at `pages` - while `RANKING.csv` ends in `renderer`, and `RENDERER-REBASELINE.json` records four
> documents whose *identical `.docx` bytes* score 5.82 -> 15.51, 8.10 -> 12.47, 2.80 -> 6.39 and
> 5.23 -> 8.47 across that boundary. `pending.py:_regressions()` compares the two CSVs with no renderer
> test, so a `share5` rise is not attributable to the engine and 86 rows at the top of the queue rest on
> that comparison. The next run should not delete those rows and must not re-sort `pending.py`: it
> should give the comparison the stamp it is missing, so a row can say "rise, instrument unattributable".

Accounts share 18% of their significant words - a different account (the cut is 50%).

## The txt

| | |
|:--|:--|
| Measured | **2026-12-20 04:29** |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **233** (95.5%) |
| Failing at least one check | **11** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 6 documents |

## Subagents

| Agent | Sent to find | Deployed | Landed | Took |
|:--|:--|--:|--:|--:|
| `regrA-03` | independent audit of this run's arithmetic on the fo | 05:33 | - | - |
| `regrB-02` | charge model vs source anchor - named the anchor arm | 05:33 | - | - |

## Timing

| | |
|:--|:--|
| Slot window | 05:23 → running · 11 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 42 |
| Longest silence | **2.1 min** — from 05:26:22, after `row 1 attempt 2: gating the pinned-only auto rewrite behind a property` |
| Silences over 2 min | 2 |
| Time with no tool call | **4 min of 10 = 41%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **3 min** | `########` |
| fix - diagnose and change the engine | **2 min** | `####` |
| record - attempt, handoff, class rows | **3 min** | `#######` |
| other - not attributed to a tool | **1 min** | `###` |

The unattributed row is 4 distinct beat(s) that matched no phase. They said:

- `fixer: dead claim cleared by a new claim - ran 23 min, last heartbeat`
- `row 1: preparing the autoEm arm, backing up the HEAD cache`
- `row 1 attempt 2: gating the pinned-only auto rewrite behind a property to test it`
## Best results this round

| Document | Before | After | Change | Google, every applicable check |
|:--|--:|--:|--:|:--|
| `415_inline_images` | 89.04 | 0.00 | -89.04 | 41/42, failing 18_displacement |
| `checkbox-acroform-08` | 59.75 | 0.32 | -59.43 | 40/42, failing 18_displacement, 51_field_values |
| `601_fillable_admission_form` | 52.39 | 0.00 | -52.39 | 39/42, failing 18_displacement, 23_line_pitch |
| `one-page-rotated-180-degrees` | 81.64 | 43.32 | -38.32 | 42/47, failing 18_displacement, 43_within_10pt_x |
| `411_nested_xobject_transforms` | 31.05 | 0.00 | -31.05 | 39/42, failing 04_chars_missing, 17_matched_runs |

## Next run

**Live stage now: B - the pending list.** Google refused 0, LibreOffice refused 0 of 244, pending 196. Read from the store by this report, not from HANDOFF.

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 196 item(s) you can close - run pending.py and take them in its order before the class below. Row 1 regression:payslip-label-left-amount-right is at 3 of 5 attempts. DO NOT build a charge: this run measured that the band needs 1640 twips (82 pt) and the engine charges 3153 (157.65 pt), and 82 pt is the model's own flow error, not the renderer's growth. Build the SOURCE ANCHOR instead - before' = sourceY - flowY for the page's last flow paragraph, refusing rather than clamping when that would exceed the sheet. The single probe that decides it is in section 6b of FINDINGS/20DEC-ROW1-PAYSLIP-THE-FOOT-BAND-IS-82PT-HIGH-AND-THE-PAGE-HAS-ROOM-20DEC-relay.md: put the anchor's computed gap in the tree's docx and render it in BOTH renderers, recording each residual beside each renderer's (rendered table bottom - flow y). If they differ by the same ~23 pt the two table bottoms do, no charge function can ever close it and the arm must be reported as a renderer split, not fitted away. Also: -Dp2w.autoEm=1.10 is now CLOSED on the Google leg (38/42, med_dy 6.5 -> 7.1) - do not spend the 185-document page-count pass on it. pending.py now deepens a shallow clone itself; the queue is 194, not 243.

> **1 item(s) parked** — each carries what was tried and what would re-open it; see the top of `HANDOFF.md`.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*

```

Written by report.py from committed files only. Every number above is read from
ROUND.json, RUN.json, ATTEMPTS.json, benchmarks/DEFECT-CLASSES.md, benchmarks/RANKING.csv
and benchmarks/RANKING-BASELINE.csv - never remembered, never estimated.
