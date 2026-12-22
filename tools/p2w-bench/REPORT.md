# Fixer report - 2026-12-22 07:04

```
# P2W Fixer - Run Report

**22 Dec 2026 · slot 07:04 → running IST · 46 min**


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
| **Self-check** | **2 disagreement(s)** - subagents: 3 deployed vs no FINDINGS filename carries Regression histo, 18-only distance - the work may be on disk under a topic name, and the next run cannot find it by id; rename it with the id first; charter: FIXER-BRIEF says: today       0 clean of 28 scored in Google;  233 clean of 244 in txt vs the stores say: ['today       0 clean of 29 scored in Google;  233 clean of 244 in txt'] - the charter every run reads first is stale; run charter.py --write |
| Restamp proof | 154 restamped row(s): 154 carry the word/document.xml this tree builds, so each verdict is true of this engine by the byte proof OWNERSHIP.md 4b allows |
| Queued for re-measure | gverify: 1 row(s) on an older engine, queued for re-measure (243 current: 243 by the byte proof, the rest on the engine stamp because the document is not built on this pod); oldest Google verdict 2026-12-18T08:55:19 (89 h ago); gate watermark: 24 of 68 frozen row(s) still open (taken 2026-12-07 17:06) |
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
| 07:27 | **reverted** | 0/None | -Dp2w.lineRule=auto -Dp2w.autoEm=1.18, built and measured on BOTH legs. Google med_dy +28.18 -> +20.10 and 13_text_colours clears; LibreOffice 5 of 88 runs out -> 68 of 88. The mechanism is arithmetic: before' + 1.15*size is 0.03*size short of the pitch on every line, so LO loses 0.26 pt a line and  |
| 07:49 | **reverted** | 0/None | carrier exact box moved into w:before (before += line - 1; line = 1), built and measured on BOTH legs. Google med_dy +20.10 -> +13.51 as the law predicted (7.41 + 4.58 pt); LibreOffice unchanged at 68 of 88 out. The arm was argued LO-advance-neutral and is not: the advance is preserved, the baseline |
| 07:49 | **reverted** | None/None |  |
| 07:49 | **reverted** | 0/None | fold the one gap carrier into the paragraph before it (59 tw of exact box removed, 3.80 pt of Google height by the 1.288 law), hand-edited .docx scored on both legs. Google med_dy 8.0 -> 4.2 exactly as predicted and worst_dy 10.33 -> 9.8; n_out 26 -> 27, still 40/42, still 18_displacement and 59_sha |

## Why nothing moved, in this run's own words

*(not written. This run did not put its reasoning in `/tmp/why-nothing-moved.md`, so the only answer to "why did nothing move" is the table above - and a table of attempts is not a diagnosis. That absence is itself the finding.)*

### The run before this one said

> Nothing became clean because the arm that works was not landed, and the arm that works closes no row
> on the five documents it was measured on: it moves median displacement by the exact number the
> arithmetic predicts (68_journal 55.7 pt of the 55.71 pt predicted from 865 tw of carrier box) and
> leaves the failing-check list identical on both legs. A displacement that large is removed from the
> page's foot, not from the run that is furthest out, and 18_displacement's tail clause fails a page on
> one run more than twice its tolerance. So the numbers improved and the verdicts did not.
>
> The honest reading is that this run bought the class its first correct model of what Google does and
> its first arm that both renderers accept, and paid for it with the slot that landing it needs. The
> next run's first job is step 1 of the plan in section 8 of the finding.

## The txt

| | |
|:--|:--|
| Measured | **2026-12-22 05:34** |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **233** (95.5%) |
| Failing at least one check | **11** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 6 documents |

## Subagents

| Agent | Sent to find | Deployed | Landed | Took |
|:--|:--|--:|--:|--:|
| `Regression history bisect` | general-purpose | 07:48 | - | not recorded |
| `18-only distance ranking` | general-purpose | 07:48 | - | not recorded |
| `Rotation mechanism audit` | general-purpose | 07:48 | - | not recorded |

## Timing

| | |
|:--|:--|
| Slot window | 07:04 → running · 46 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 19 |
| Longest silence | **21.7 min** — from 07:05:23, after `pending.py: reading the pending gate` |
| Silences over 2 min | 3 |
| Time with no tool call | **41 min of 44 = 92%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **2 min** | `#` |
| measure or build - a conversion, screen or compile writes no beacon | **38 min** | `###################` |
| other - not attributed to a tool | **3 min** | `##` |

The unattributed row is 2 distinct beat(s) that matched no phase. They said:

- `fixer: dead claim cleared by a new claim - ran 1 min, found dead, no beat`
- `finding + patch committed and pushed; releasing the slot`
## Best results this round

| Document | Before | After | Change | Google, every applicable check |
|:--|--:|--:|--:|:--|
| `415_inline_images` | 89.04 | 0.00 | -89.04 | 41/42, failing 18_displacement |
| `checkbox-acroform-08` | 59.75 | 0.32 | -59.43 | 40/42, failing 18_displacement, 51_field_values |
| `601_fillable_admission_form` | 52.39 | 0.00 | -52.39 | 39/42, failing 18_displacement, 23_line_pitch |
| `one-page-rotated-180-degrees` | 81.64 | 43.32 | -38.32 | 42/47, failing 18_displacement, 43_within_10pt_x |
| `411_nested_xobject_transforms` | 31.05 | 0.00 | -31.05 | 39/42, failing 04_chars_missing, 17_matched_runs |

## Next run

**Live stage now: B - the pending list.** Google refused 0, LibreOffice refused 0 of 244, pending 178. Read from the store by this report, not from HANDOFF.

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 178 item(s) you can close - run pending.py and take them in its order before the class below. Row 1 regression:payslip-label-left-amount-right is at 3 of 5 attempts. DO NOT build a charge: this run measured that the band needs 1640 twips (82 pt) and the engine charges 3153 (157.65 pt), and 82 pt is the model's own flow error, not the renderer's growth. Build the SOURCE ANCHOR instead - before' = sourceY - flowY for the page's last flow paragraph, refusing rather than clamping when that would exceed the sheet. The single probe that decides it is in section 6b of FINDINGS/20DEC-ROW1-PAYSLIP-THE-FOOT-BAND-IS-82PT-HIGH-AND-THE-PAGE-HAS-ROOM-20DEC-relay.md: put the anchor's computed gap in the tree's docx and render it in BOTH renderers, recording each residual beside each renderer's (rendered table bottom - flow y). If they differ by the same ~23 pt the two table bottoms do, no charge function can ever close it and the arm must be reported as a renderer split, not fitted away. Also: -Dp2w.autoEm=1.10 is now CLOSED on the Google leg (38/42, med_dy 6.5 -> 7.1) - do not spend the 185-document page-count pass on it. pending.py now deepens a shallow clone itself; the queue is 194, not 243.

> **1 item(s) parked** — each carries what was tried and what would re-open it; see the top of `HANDOFF.md`.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*

```

Written by report.py from committed files only. Every number above is read from
ROUND.json, RUN.json, ATTEMPTS.json, benchmarks/DEFECT-CLASSES.md, benchmarks/RANKING.csv
and benchmarks/RANKING-BASELINE.csv - never remembered, never estimated.
