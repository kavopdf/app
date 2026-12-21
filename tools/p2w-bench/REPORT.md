# Fixer report - 2026-12-21 04:59

```
# P2W Fixer - Run Report

**21 Dec 2026 · slot 04:59 → running IST · 44 min**


## Clean count

| | |
|---|---:|
| **Documents clean in Google** | **21** |
| Why this line exists | a probe that refutes a patch is measurement, not progress - this is the number that says whether a document became usable |
| **1 check from clean** | **3** documents - one class fix finishes each outright |
| 2 checks from clean | 3 documents |
| 3 or more | 12 documents |

## Progress

| Check-instances passing | **9741** of 10590 (92.0%) on 243 documents |
| Check-instances still failing | **849** |
| Kept attempts vs documents clean | **17** classes with a kept attempt, **8** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **0** of those 8 were scored on the full 47-check set; the other 8 carry a verdict from an older, smaller set |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| **Self-check** | **5 disagreement(s)** - gverify engines: 1 engine over the 1 row(s) that are not this tree's document vs 243 row(s) are the tree's document and were measured for it; gverify-lo engines: 1 engine over the 234 row(s) that are not this tree's document vs 10 row(s) are the tree's document and were measured for it; oldest Google stamp: 2026-12-18T08:55:19 (63 h ago) vs the oldest verdict in the store is a day or more old |
| Restamp proof | 158 restamped row(s), and 158 of them carry the word/document.xml this tree builds, so each verdict is true of this engine by the byte proof OWNERSHIP.md 4b allows |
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
| 05:41 | **reverted** | None/None | attempt 3: built the floating-table construct (w:tblpPr) for upright anchored text - the only construct Google keeps as real text (5 probes: text kept, delta 0.2/0.3 pt; rotation ignored; 2nd table per page stacks). Engine b39e93d11eba7402, 26 of 244 .docx moved, 25 carry tblpPr. LibreOffice instrum |

## Why nothing moved, in this run's own words

*(not written. This run did not put its reasoning in `/tmp/why-nothing-moved.md`, so the only answer to "why did nothing move" is the table above - and a table of attempts is not a diagnosis. That absence is itself the finding.)*

### The run before this one said

> The row was diagnosed and the diagnosis was measured twice, and the fix it points at was built and
> then withdrawn because it made 26 documents worse.
>
> 1. THE REGRESSION IS THE ROW RUNG, AND GOOGLE SAYS SO. Row 1's document
> (`14_stamp_chars_positioned_td`) lost `18_displacement` and `59_shape_anchor` after `8fb4f5035`
> landed the rung (pre-rung 26 Nov: 38/42; now 36/42). Measured today, in Google, same tool, both
> legs: declared 350 (rung on) lays 17.25 pt per row; declared 360 (rung withheld) lays 18.00 pt —
> the page's own pitch. LibreOffice share5 6.84 -> 4.21. So the rung is costing this document
> 0.75 pt per row in the renderer the user opens.
>
> 2. THE LAW THE RUNG IS GATED ON IS WRONG. A ten-table probe (five unruled, five ruled, cell content
> 10 pt so the declaration binds) put in Google once: 340->345, 345->345, 350->345, 355->360,
> 360->360 unruled and 280->285, 285->285, 290->285, 295->300, 300->300 ruled. Ten of ten land on
> `round(d/15)*15`; ten of ten miss `(round(d/15)+1)*15`. The bucket the code adds does not exist.
>
> 3. AND THE LAW CANNOT BE CORRECTED ALONE. Built it, rebuilt the corpus, measured all 72 documents
> whose bytes moved: WORSE 26, BETTER 30, SAME 15. `payslip-label-left-amount-right` 9.27 -> 31.07,
> `74_balance_sheet_indented_subitems` 0.23 -> 18.15, `36_embedded_subset_font` 0.01 -> 11.47,
> `80_gstin_pan_cin_ifsc_table` 5.41 -> 15.95. On those rows the engine's declaration sits about
> half a point above the page's own pitch and the ten twips are absorbing that half point: the rung
> is a general −0.5 pt row correction, not only a bucket repair. Withdrawn, because no document may
> get worse on any renderer, and reverted cleanly (engine 52aee07e3fb0f26f, corpus 0 changed,
> `regress.py --check` PASS, debt 170).
>
> The missing quantity is the same one the previous run found missing for the cell fill: what the
> source page drew between the row's text and the row's foot. Both constructs need that row test
> before either can be landed, and neither can be landed without it.
>
> 4. WHAT IS LEFT ON THIS DOCUMENT IS NOT THE RUNG. Google's export of it contains no stamp text at
> all — `SUNRISE FASTENERS` and `QUALITY ASSURED` are absent from both builds' exports while
> LibreOffice keeps all 32 characters. That is its `04_chars_missing`, and no row height can reach
> it. The arm to measure is a construct Google reads for positioned text (`w:tblpPr`, a floating
> table: every cell of this document's own table survives the export), not another rotation form —
> the rotation in the .docx is already correct and `35_rotation` passes.

## The txt

| | |
|:--|:--|
| Measured | **2026-12-21 05:31** |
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
| Slot window | 04:59 → running · 44 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 71 |
| Longest silence | **9.9 min** — from 05:00:09, after `pending.py: reading the pending gate` |
| Silences over 2 min | 4 |
| Time with no tool call | **26 min of 43 = 60%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **2 min** | `#` |
| build - compiling the engine | **8 min** | `#####` |
| measure or build - a conversion, screen or compile writes no beacon | **25 min** | `##############` |
| other - not attributed to a tool | **3 min** | `##` |

The unattributed row is 3 distinct beat(s) that matched no phase. They said:

- `heartbeat from a run that does not hold fixer: cloned, about to claim`
- `read txbx writer, two agents returned: floating table keeps text in Google (delta 0.2/0.3pt), rotation ignored`
- `heartbeat from a run that does not hold fixer: gverify: measuring final 2 documents through Google`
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

```

Written by report.py from committed files only. Every number above is read from
ROUND.json, RUN.json, ATTEMPTS.json, benchmarks/DEFECT-CLASSES.md, benchmarks/RANKING.csv
and benchmarks/RANKING-BASELINE.csv - never remembered, never estimated.
