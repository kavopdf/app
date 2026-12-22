# P2W Fixer - Run Report

**22 Dec 2026 · slot 07:04 → running IST · 45 min**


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

## What this run worked, and what it measured

Stage A is closed on both renderers — **0 Google refusals, 0 LibreOffice** — so this is Stage B and
the pending list is the work. Two rows were taken, in the list's own order.

**Row 1, `regression:02_stamp_rotated_15deg_upleft`, attempt 4 of 5.** Its own regression signal is not
the defect: `pending.py` reports `share5 0.00 -> 0.17`, and `RANKING.csv` reads `signature=clean`,
`problem=none`, `max_pt 2.88` — the same 2.88 as the 15 Nov baseline. 0.17 % of the ink moved past a
5 px window; nothing moved 0.17 pt.

| leg | verdict | runs out | budget | median dy |
|:--|:--|--:|--:|--:|
| Google | 37/42 FAIL | 75 of 86 | 5 | **+28.18 pt** |
| LibreOffice | 40/42 | 5 of 88 | 5 | **+0.75 pt** |

LibreOffice is at its budget, so it is right. The whole failure is a Google-vs-LibreOffice divergence,
and it is three excesses that accumulate, not one displacement.

Three probes, one variable each, on the Google export of the same `.docx`:

| probe | change | asked | delivered | ratio |
|:--|:--|--:|--:|--:|
| `w:before` | 267 -> 567 tw | +15.00 pt | **+15.00 pt** | 1.000 |
| `w:line` exact | 115 -> 175 tw | +3.00 pt | **+6.86 pt** | 2.287 |
| `w:line` exact | 115 -> 415 tw | +15.00 pt | **+34.33 pt** | 2.289 |

Linear through the origin, no constant term: **Google lays an exact line box at 2.288x its ask** where
Word and LibreOffice lay 1x, and **`w:before` is exact on both**. The published model in
`FINDINGS/18_dB-01-...-03DEC-agent.md` section 1 predicts 0.48 pt where the probe measured 6.86 pt — it
is wrong by fourteen times, and every attempt at this class has steered by it.

## The four arms, each measured on both renderers

| arm | Google med dy | Google runs out | LO med dy | LO runs out | outcome |
|:--|--:|--:|--:|--:|:--|
| HEAD | +28.18 | 75 of 86 | +0.75 | 5 of 88 | - |
| `-Dp2w.lineRule=auto -Dp2w.autoEm=1.18` | +20.10 | 72 of 86 | -3.35 | **68 of 88** | reverted - LO wrecked |
| + carrier box moved into `w:before` | +13.51 | 72 of 86 | -3.35 | **68 of 88** | reverted - advance kept, baseline not |
| **fold carrier into the paragraph before it** | **+15.9** | 75 of 86 | **+0.75** | **5 of 88** | built, measured, **not landed** |

The fold is the first arm in this class that is neutral on LibreOffice and an improvement on Google at
once, and it is neutral by arithmetic: a carrier's LO advance is exactly `before + line` in twips, so
adding both to the previous paragraph preserves it to the twip. Measured on six documents, hand-edited
then scored on both renderers:

| document | LO passed/total before -> after | Google med_dy |
|:--|:--|:--|
| `68_journal_wide_table_spanning` | 40/42 -> **40/42** | +67.5 -> **+11.8** |
| `360_restaurant_menu` | 38/42 -> **38/42** | +45.1 -> **+30.1** |
| `25_signature_block_underscores_txtpos` | 41/42 -> **41/42** | +9.8 -> **+7.5** |
| `22_invoice_four_columns_txtpos` | 41/42 -> **41/42** | +15.4 -> **+12.8** |
| `73_marksheet_subject_marks_grade` | 42/42 -> **42/42** | +5.8 -> **+1.4** |
| `52_one_cm_margin_wide_body` (row 2) | 42/42 -> **42/42** | +8.0 -> **+4.2** |

Same failing-check list on both legs for every one. 130 of 244 documents carry a foldable carrier and
**0 of the 21 Google-clean ones** do, so the arm cannot spend the clean count.

## Why the patch in hand did not land

The gate refused it, in its own words:

```
docx: 130 document(s) have NO measurement of the bytes this change produces
REFUSED. This commit would land a regression or an unmeasured engine.
```

The pass rewrites `word/document.xml` on 130 documents, so their verdicts describe bytes the build no
longer emits. Landing it means re-measuring those 130 on both legs, and the engine stamp moves as well,
so all 244 Google records go stale at once. This run did not have the slot left to pay that price: the
engine was reverted, the corpus rebuilt on the reverted engine, and `regress.py --check` **PASSES**
again. The patch is committed, not lost, at
`tools/p2w-bench/PATCHES/fold-gap-carriers-22DEC-measured-not-landed.patch`, with the five-step
measurement plan written into the finding.

## Why nothing became clean, in this run's own words

Because the arm that works closes no row on any of the six documents it was measured on, and the arm
that might have was refuted. The fold removes the page's **block** offset — `med_dy` falls to 1.4, 1.8,
4.2 — and every one of those pages still fails, because `18_displacement` has a second clause: a run
more than **twice its own tolerance** out fails the page whatever the budget says. A block shift and one
stray run are two different defects and this arm owns only the first.

That is the run's most useful result after the law itself. The 47 documents that fail **only**
`18_displacement` are not one problem, and they are now ranked by what each needs
(`FINDINGS/18-DISPLACEMENT-ONLY-RANKED-22DEC.csv`): **4 need under 1 pt** (`27_two_column_left_short_txtpos`
0.10, `31_times_body_arial_headings` 0.31, `checkbox-mixed-07` 0.32, `legal-pleading-us-01` 0.67), 9
under 5 pt, 18 under 10 pt; 25 need 20 pt or more and 11 need 100 pt or more, up to 532 pt. A cheap head
and an expensive tail, and the four sub-1-pt documents carry no foldable carrier, so they need a
different lever: where a baseline is put, not how the flow is spaced.

## Two bugs the arm found, both worth the file

* A paragraph can contain a paragraph (`wps:txbx -> w:txbxContent -> w:p`), so the first `</w:p>`
  closes the inner one. Naive matching left `w:txbxContent` unclosed and `soffice` answered "source file
  could not be loaded".
* The body's last top-level child is a bare `<w:sectPr>`, not a paragraph. A scanner that appends only
  the children it classified drops it: `w:pgSz` and `w:pgMar` went missing and the same document that
  reads +0.75 pt read **+47.65 pt**.

Both produced a document that looked structurally right and measured 10-30 pt wrong, which is why both
legs are measured before anything is committed.

## The three agents, and what each one landed

| agent | what it produced |
|:--|:--|
| regression history bisect | corrected row 1's premise: `04`, `13` and `35` fail on **every** dated record from 25 Nov to 20 Dec, so they are standing defects and the in-window regression is `18` + `59` |
| 18-only distance ranking | the 47-row ranking above, in `FINDINGS/18-DISPLACEMENT-ONLY-RANKED-22DEC.csv` |
| rotation mechanism audit | `35_rotation` located: `stampBox` (DocxWriter.java:8216-8413) bakes the angle into sheared `custGeom` vertices and passes `rotDeg = 0f` at 8402; the angle is available as `lineAngle` and used only for placement. Adding `a:xfrm rot` would rotate twice, and the engine's own comment at 8680-8683 says LibreOffice ignores it on a text box |

## What remains

* 178 pending rows, 2 rows worked, 0 closed.
* The fold arm needs its 130-document re-measurement on both legs. That is the next run's first job and
  the plan is written down.
* Before any `35_rotation` patch: measure whether LibreOffice honours `a:xfrm rot` on a `wps:wsp` text
  box at all. If it does not, the angle has to come from the geometry and the defect is not "no `rot`"
  but "the text inside the sheared frame is not sheared with it". 12 documents fail the check.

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
| Slot window | 07:04 → running · 45 min |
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

  written to tools/p2w-bench/REPORT.md - commit it, so the report survives the run
