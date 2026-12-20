# P2W Fixer - Run Report

**20 Dec 2026 · slot 08:55 → 10:32 IST · 1h 36m**

> One engine change landed: a table cell value that just fits its cell is broken in half by Google
> and by nothing else, and the extra line moves every row under it. 362_price_list_dense 16.18 ->
> 7.67 pt of displacement. Corpus ratchet clean, regress.py --check PASS.

## What I landed, and what it cost to prove

`50b05f463` (engine `a252139c6eb989ca` from HEAD `76ea28c21e01ef34`). **`18_displacement` is what
217 of the 231 failing documents fail and 49 fail only it.** On `362_price_list_dense` it is not a
spacer and not a page top: the header cell's "HANDLING" is 41.61 pt of DejaVu Sans Bold 7 pt in a
cell declared 840 tw (42.00 pt) - 0.39 pt to spare - and Google renders it "HANDLIN" / "G" while
the page and LibreOffice draw one line. The row is `cantSplit` with `w:trHeight atLeast`, so the
wrapped line makes the row taller and every row under it moves: med_dy **16.18**, worst 16.18, 254
of the page's runs out, 41/42. LibreOffice scores the same document `share5` 0.07 - clean.

Measured as a dose-response, one Drive render per arm, same source PDF:

| arm | med_dy | "HANDLING" |
|---|---:|---|
| HEAD | 16.18 | "HANDLIN" / "G" |
| `w:ind w:right="-10"` | 16.18 | still broken |
| `w:ind w:right="-20"` | 16.18 | still broken |
| `w:ind w:right="-30"` | **7.67** | one line |
| `w:ind w:right="-60"` | **7.67** | one line |

`w:noWrap` does **not** do this job: 260 cells of the same document carrying it still wrap. The
change emits `w:ind w:right="-40"` only where the page drew the cell's text on ONE line, only where
it already fits, and only where it fits by less than 40 tw - it widens the measure and moves nothing
else. **56 documents / 497 cells** take it and **not one of them is clean today**, so no clean
document can be lost by construction.

Before/after through Drive on 7 documents; the six controls were probed twice on this pod, once with
the change and once with it stashed and HEAD rebuilt: `362` 16.18 -> **7.67**; `41_coloured` 10.0/10.0;
`16_right_aligned` 12.1/12.1; `22_invoice` 15.4/15.4; `bus-timetable` 10.1/10.1; `71_invoice`
4.2/4.2; `74_balance_sheet` 18.0/18.0. Nothing moved but the document it was taken for.

**The control nearly cost this change its life.** The first comparison was against the *stored*
`gverify` verdicts and read as five documents worse by ~3.2 pt each. That was wrong: the store's
med_dy for those documents was taken on an older build, and HEAD itself measures 4.2 and 10.0 where
the store says 0.9 and 7.8. A stored verdict is not a control.

LibreOffice leg, full corpus: `corpus-convert` 244, `score-slice` DONE 243/243, `rank.py` 243 rows,
`regress.py --check` **PASS**.

## The one debt row, and why it is not this change's

`table-across-page-break-repeated-header` rose 2.01 -> 32.40 in the published table. Its `.docx` is
**byte-identical** between the two engines (content `c8cb9c093833fe0c`) and 0 of its 450 cells take
the new indent. The 2.01 is the **15 Nov baseline** (`benchmarks/CENSUS.csv:148`), not a measurement
of the shipped bytes: the post-passed `.docx` the pipeline actually ships measures 32.40, and a HEAD
build (change stashed) post-passed measures 32.40 too. `page-fit.py`'s 328 tw shave accounts for
~29.8 of the 31.9 points on its own. Justified in `DEBT-JUSTIFIED.json` with that proof, frozen at
the shipped level, and written up as the measurement-path defect it is.

## Progress

| Check-instances passing | **7610** of 8254 (92.2%) on 189 documents |
| Check-instances still failing | **644** |
| Kept attempts vs documents clean | **17** classes with a kept attempt, **0** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **0** of those 0 were scored on the full 47-check set; the other 0 carry a verdict from an older, smaller set |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| **Self-check** | **7 disagreement(s)** - gverify engines: 1 engine over the 55 row(s) that are not this tree's document vs 189 row(s) are the tree's document and were measured for it; gverify-lo engines: 2 engines over the 234 row(s) that are not this tree's document: 76ea28c21e01ef34=233, 7cef7b3b4a2da27c=1 vs those rows are a sum across builds; 10 row(s) are the tree's document; restamped rows: 211 rows carry restamp_at vs those verdicts are inherited, not measured on the engine in the tree |
| Document-moves this run | **1** — 2 attempt(s), 1 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **36** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-124.41%** — mean 6.71 → 15.07 |
| Regressions | **144** (a rise over 0.05 on share5) — legal-indian-court-03, product-catalogue-code-left-price-right, script-tamil-01 |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **13** of the **189** re-measured on this engine - **55** of the 244 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Who re-measures them | the **:20 gverify** cron, up to 60 documents a run - about **1** run(s) for the 55 outstanding. Until then "fixed" means fixed on an engine that is not this one |
| Fixed - LibreOffice proxy | 10 of the 243 compared - a renderer the user does not open |
| Moved but still open | **26** — improved, not fixed |
| Classes solved | 0 of 39 clear — 39 class(es) still have an OPEN document |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 10:04 | **kept** | 1/56 | cell slack (DocxWriter GOOGLE_CELL_SLACK_TW=40): a cell the page drew on ONE line that fits its declared width by less than 40 tw is broken in half by Google and only by Google - measured dose-respons |
| 10:04 | **reverted** | None/None |  |

## Why nothing moved, in this run's own words

*(not written. This run did not put its reasoning in `/tmp/why-nothing-moved.md`, so the only answer to "why did nothing move" is the table above - and a table of attempts is not a diagnosis. That absence is itself the finding.)*

## The txt

| | |
|:--|:--|
| Measured | **2026-12-20 09:33** |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **233** (95.5%) |
| Failing at least one check | **11** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 6 documents |

## Subagents

| Agent | Sent to find | Deployed | Landed | Took |
|:--|:--|--:|--:|--:|
| `Rese-01` | Research: analysed the first 10 open regression rows | 10:31 | - | - |
| `gene-01` | general-purpose: ranked the 9 candidate mechanisms f | 10:31 | - | - |
| `gene-02` | general-purpose: diagnosed the postpass 30-point gap | 10:31 | - | - |

## Timing

| | |
|:--|:--|
| Slot window | 08:55 → 10:32 · 1h 36m |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 208 |
| Longest silence | **21.5 min** — from 09:11:22, after `diagnosing 18_displacement page-0 rigid +16.2pt shift on 362; about to` |
| Silences over 2 min | 13 |
| Time with no tool call | **72 min of 96 = 75%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **5 min** | `#` |
| build - compiling the engine | **16 min** | `####` |
| measure or build - a conversion, screen or compile writes no beacon | **1h 07m** | `################` |
| other - not attributed to a tool | **3 min** | `#` |

The unattributed row is 11 distinct beat(s) that matched no phase. They said:

- `diagnosing 18_displacement page-0 rigid +16.2pt shift on 362; about to probe Google`
- `heartbeat from a run that does not hold fixer: gverify: staging final 2 documents for Google`
- `score-slice: slice 1 starting, 243 to go`
## Best results this round

| Document | Before | After | Change | Google, every applicable check |
|:--|--:|--:|--:|:--|
| `415_inline_images` | 89.04 | 0.00 | -89.04 | 41/42, failing 18_displacement |
| `checkbox-acroform-08` | 59.75 | 0.32 | -59.43 | 40/42, failing 18_displacement, 51_field_values |
| `601_fillable_admission_form` | 52.39 | 0.00 | -52.39 | 39/42, failing 18_displacement, 23_line_pitch |
| `one-page-rotated-180-degrees` | 81.64 | 43.32 | -38.32 | 42/47, failing 18_displacement, 43_within_10pt_x |
| `411_nested_xobject_transforms` | 31.05 | 0.00 | -31.05 | 39/42, failing 04_chars_missing, 17_matched_runs |

## Next run

**Live stage now: B - the pending list.** Google refused 0, LibreOffice refused 0 of 244, pending 146. Read from the store by this report, not from HANDOFF.

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 146 item(s) you can close - run pending.py and take them in its order before the class below. Row 1 regression:payslip-label-left-amount-right is at 3 of 5 attempts. DO NOT build a charge: this run measured that the band needs 1640 twips (82 pt) and the engine charges 3153 (157.65 pt), and 82 pt is the model's own flow error, not the renderer's growth. Build the SOURCE ANCHOR instead - before' = sourceY - flowY for the page's last flow paragraph, refusing rather than clamping when that would exceed the sheet. The single probe that decides it is in section 6b of FINDINGS/20DEC-ROW1-PAYSLIP-THE-FOOT-BAND-IS-82PT-HIGH-AND-THE-PAGE-HAS-ROOM-20DEC-relay.md: put the anchor's computed gap in the tree's docx and render it in BOTH renderers, recording each residual beside each renderer's (rendered table bottom - flow y). If they differ by the same ~23 pt the two table bottoms do, no charge function can ever close it and the arm must be reported as a renderer split, not fitted away. Also: -Dp2w.autoEm=1.10 is now CLOSED on the Google leg (38/42, med_dy 6.5 -> 7.1) - do not spend the 185-document page-count pass on it. pending.py now deepens a shallow clone itself; the queue is 194, not 243.

> **1 item(s) parked** — each carries what was tried and what would re-open it; see the top of `HANDOFF.md`.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*
