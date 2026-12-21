# P2W Fixer - Run Report

**21 Dec 2026 · slot 09:20 → running IST · 24 min**


## Clean count

| | |
|---|---:|
| **Documents clean in Google** | **13** |
| Clean on an engine that is not in the tree | **8** - not counted above, and not this engine's number |
| Why this line exists | a probe that refutes a patch is measurement, not progress - this is the number that says whether a document became usable |
| **1 check from clean** | **47** documents - one class fix finishes each outright |
| 2 checks from clean | 49 documents |
| 3 or more | 126 documents |

## Progress

| Check-instances passing | **9413** of 10262 (91.7%) on 235 documents |
| Check-instances still failing | **849** |
| Kept attempts vs documents clean | **17** classes with a kept attempt, **8** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **0** of those 8 were scored on the full 47-check set; the other 8 carry a verdict from an older, smaller set |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| **Self-check** | **6 disagreement(s)** - gverify engines: 1 engine over the 9 row(s) that are not this tree's document vs 235 row(s) are the tree's document and were measured for it; gverify-lo engines: 1 engine over the 234 row(s) that are not this tree's document vs 10 row(s) are the tree's document and were measured for it; oldest Google stamp: 2026-12-18T08:55:19 (67 h ago) vs the oldest verdict in the store is a day or more old |
| Restamp proof | 158 restamped row(s), and 158 of them carry the word/document.xml this tree builds, so each verdict is true of this engine by the byte proof OWNERSHIP.md 4b allows |
| Document-moves this run | **0** — 1 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **33** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-122.60%** — mean 6.71 → 14.95 |
| Regressions | **143** (a rise over 0.05 on share5) — legal-indian-court-03, product-catalogue-code-left-price-right, script-tamil-01 |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **13** of the **235** re-measured on this engine - **9** of the 244 scored are still on an older engine, and **8** of those were clean on the engine they were measured with |
| Who re-measures them | the **:20 gverify** cron, up to 60 documents a run - about **1** run(s) for the 9 outstanding. Until then "fixed" means fixed on an engine that is not this one |
| Fixed - LibreOffice proxy | 10 of the 243 compared - a renderer the user does not open |
| Moved but still open | **23** — improved, not fixed |
| Classes solved | 0 of 38 clear — 38 class(es) still have an OPEN document |
| The rotation says | `18_displacement` - the run chose `regression:07_stamp_over_table` by hand instead |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 09:36 | **reverted** | 0/None | attempt 3: bisected the regression to two commits by rebuilding and re-scoring the document at 14 engine commits: 338630864 (27 Nov, single-line cell written at its row height) 1.82 -> 2.75 and e3d0ac784 (09 Dec, re-land the auto line box) 2.70 -> 4.05, recall 100.00 -> 97.08. Then tested the 15 Dec |

## Why nothing moved, in this run's own words

> Nothing moved because this row is not one commit and neither commit can be reverted, and the
> mechanism the next attempt must attack is a different construct from the one the row is filed
> under.
>
> The row is `regression:07_stamp_over_table`: 1.82 on 15 Nov, 4.05 at HEAD. Bisected over 14
> rebuilt engines it is TWO commits - `338630864` (27 Nov) took it 1.82 -> 2.75 and `e3d0ac784`
> (09 Dec) took it 2.70 -> 4.05 and dropped recall 100.00 -> 97.08. The first carries two
> documents at 42/42; the second cleared 31 refusals. Reverting either is the trade the brief
> forbids.
>
> The obvious suspect inside `e3d0ac784` was the 15 Dec autoPage cell arm at
> `DocxWriter.java:10417`. It is not the cause: a `p2w.cellauto=0` guard measured 4.05 / 97.08
> with the arm on AND off. That is this run's negative result and it saves the next run a build.
>
> What the construct does to the page was measured, not reasoned: it rewrites 30 of 79
> paragraphs into `w:lineRule="exact"` and shrinks the table rows' declared pitch 328 -> 290 tw
> while `w:trHeight` stays at 328, and the LibreOffice render then loses exactly `Grand` and
> `3,14,854.40` - the invoice's grand-total row.
>
> Google's own 20 Dec record names the real mechanism: every row is out by +12.19, +11.44,
> +10.69, +9.94 pt, exactly 0.75 pt per row. That is Google's row-height bucket, the same
> quantity the 16 Dec row-height finding measured from the other side. The ramp accumulates and
> the last row leaves the page. So the next arm is to declare `w:trHeight` on the 0.75 pt grid -
> one construct, one `measure1.py`, one `regress.py --check` - and not to touch the auto
> construct at all.
>
> The run did not take a class from the rotation (`18_displacement`) because Stage B says the
> pending list is the work in its own order, and `pending.py` printed this regression as row 1.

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

| Agent | Sent to find | Deployed | Landed | Took |
|:--|:--|--:|--:|--:|
| `075p-01` | 075pt ramp survey (Explore): 9 of 244 documents show | 09:43 | - | - |
| `OCR -01` | OCR sidecar diagnosis (Explore): the 8 scans build e | 09:43 | - | - |

## Timing

| | |
|:--|:--|
| Slot window | 09:20 → running · 24 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 19 |
| Longest silence | **8.8 min** — from 09:20:08, after `pending.py: reading the pending gate` |
| Silences over 2 min | 3 |
| Time with no tool call | **22 min of 23 = 93%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **0 min** | `#` |
| measure or build - a conversion, screen or compile writes no beacon | **15 min** | `#####################` |
## Best results this round

| Document | Before | After | Change | Google, every applicable check |
|:--|--:|--:|--:|:--|
| `415_inline_images` | 89.04 | 0.00 | -89.04 | 41/42, failing 18_displacement |
| `checkbox-acroform-08` | 59.75 | 0.32 | -59.43 | 40/42, failing 18_displacement, 51_field_values |
| `601_fillable_admission_form` | 52.39 | 0.00 | -52.39 | 39/42, failing 18_displacement, 23_line_pitch |
| `one-page-rotated-180-degrees` | 81.64 | 43.32 | -38.32 | 42/47, failing 18_displacement, 43_within_10pt_x |
| `411_nested_xobject_transforms` | 31.05 | 0.00 | -31.05 | 39/42, failing 04_chars_missing, 17_matched_runs |

## Next run

**Live stage now: B - the pending list.** Google refused 0, LibreOffice refused 0 of 244, pending 190. Read from the store by this report, not from HANDOFF.

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 190 item(s) you can close - run pending.py and take them in its order before the class below. Row 1 regression:payslip-label-left-amount-right is at 3 of 5 attempts. DO NOT build a charge: this run measured that the band needs 1640 twips (82 pt) and the engine charges 3153 (157.65 pt), and 82 pt is the model's own flow error, not the renderer's growth. Build the SOURCE ANCHOR instead - before' = sourceY - flowY for the page's last flow paragraph, refusing rather than clamping when that would exceed the sheet. The single probe that decides it is in section 6b of FINDINGS/20DEC-ROW1-PAYSLIP-THE-FOOT-BAND-IS-82PT-HIGH-AND-THE-PAGE-HAS-ROOM-20DEC-relay.md: put the anchor's computed gap in the tree's docx and render it in BOTH renderers, recording each residual beside each renderer's (rendered table bottom - flow y). If they differ by the same ~23 pt the two table bottoms do, no charge function can ever close it and the arm must be reported as a renderer split, not fitted away. Also: -Dp2w.autoEm=1.10 is now CLOSED on the Google leg (38/42, med_dy 6.5 -> 7.1) - do not spend the 185-document page-count pass on it. pending.py now deepens a shallow clone itself; the queue is 194, not 243.

> **1 item(s) parked** — each carries what was tried and what would re-open it; see the top of `HANDOFF.md`.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*


  written to tools/p2w-bench/REPORT.md - commit it, so the report survives the run

## The two counts that decide the stage

Read live, this run, from the tools that own them:

    refused (page count), both gates: google 0, libreoffice 0
    (235 documents carry a Google verdict on this engine, 244 a LibreOffice one)

Stage A is therefore done and Stage C is not open. `pending.py` prints 188, not zero, so this
is **Stage B** and row 1 was the row.

## Clean counts, Google first

    Google Docs : 21 of 244 pass every check offered
    LibreOffice : 70 of 244 pass every check offered

The Google number is the one that matters and it is the lower one. `gverify.py --report`
prints 13 pass every check offered over the 235 documents that carry a verdict on this engine; the nine
without a verdict are the difference between 13 and 21.

## Patches in hand

None in the engine - deliberately. One candidate was built and measured and is a no-op, so it
was reverted rather than landed. What landed is the evidence, in `a232f55a8`:
`FINDINGS/21DEC-THE-07-REGRESSION-IS-TWO-COMMITS-AND-THE-MECHANISM-IS-THE-075PT-ROW-BUCKET-21DEC-relay.md`.
`regress.py --check` PASS, both formats, "no document got worse, and no new one joined the
debt", engine bytes unchanged.

## The instrument, repaired

The pod was cold: no JDK, no corpus, no `.docx`, and `gverify.py --report` said
`NOT BUILT HERE: 244 of 244` while scoring 26 documents. This run fetched a JDK, fetched the
corpus (**244 PDFs, 0 missing**) and converted **244 of 244 `.docx` in 2.9 min** on the tree
engine `52aee07e3fb0f26f`. `--report` now answers over 235 verified / 0 refused and `--matrix`
over all 244 pairs.

**What remains on the instrument, now diagnosed.** The nine records with no verdict are a build
defect, not a document defect. The eight image-only scans (`hand-note-*` x4, `scan-*` x4) all
built to the same `word/document.xml` (`2578c1fe`) because `tesserocr` is not provisioned on the
`--ensure` path: `ocr-sidecar.py` IS called (`corpus-convert.py:971`), the import at
`ocr-sidecar.py:52` sits outside its own `try`, `ensure_sidecar()` swallows the
`ModuleNotFoundError` at `:409`, and `quiet=True` at `:971` hides it. Provisioned, all eight
write 533/510/437/225/710/471/362/740 characters in 19.9 s. That is the cheapest way to give
nine documents a verdict, and it is written up in
`FINDINGS/21DEC-THE-SCANS-BUILD-EMPTY-BECAUSE-TESSEROCR-IS-NOT-PROVISIONED-21DEC-agentB.md`.
