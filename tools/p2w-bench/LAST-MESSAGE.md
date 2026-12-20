# P2W Fixer - Run Report

**21 Dec 2026 · slot 01:01 → running IST · 1h 17m**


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
| **Self-check** | **6 disagreement(s)** - gverify engines: 1 engine over the 1 row(s) that are not this tree's document vs 243 row(s) are the tree's document and were measured for it; gverify-lo engines: 1 engine over the 234 row(s) that are not this tree's document vs 10 row(s) are the tree's document and were measured for it; oldest Google stamp: 2026-12-18T08:55:19 (60 h ago) vs the oldest verdict in the store is a day or more old |
| Restamp proof | 158 restamped row(s), and 158 of them carry the word/document.xml this tree builds, so each verdict is true of this engine by the byte proof OWNERSHIP.md 4b allows |
| Document-moves this run | **0** — 2 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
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
| 01:25 | **reverted** | None/None | ATTEMPT 4 of 5 - the autoPage conjunct is NOT this row's lever: REFUTED BY BYTES, not by reasoning. 1. READ: DocxWriter.java:10417 declares a single-line cell's box as Google's 1.18em box and takes the difference out of w:before, scoped by 'ctx.autoPage && rowParts <= 1 && cellSz > 0f && cellBoxTw > |
| 02:17 | **reverted** | None/None | ATTEMPT 5 of 5 - THE BOUND IS rowParts <= 1, AND DROPPING IT TRADES. 1. READ+INSTRUMENTED: every bound of the arm at DocxWriter.java:10417 was made to print on a build kept out of tree. Two writer passes; the second (autoPage=true) is the one whose values reach word/document.xml. Of 75 cells, 35 fai |

## Why nothing moved, in this run's own words

*(not written. This run did not put its reasoning in `/tmp/why-nothing-moved.md`, so the only answer to "why did nothing move" is the table above - and a table of attempts is not a diagnosis. That absence is itself the finding.)*

### The run before this one said

> See "This run" below: the row was measured, not moved, and the reason is named with four renders.
>
>
>
>
>
>
>
>
> # Why nothing moved: no document became clean this run
>
> **Stage B** — Google refusals 0 of 243, LibreOffice 0 of 244, pending 184 at the claim. So the pending
> list was the work, and row 1 of it was taken.
>
> Row 1 is `regression:06_rect_paid_stamp_red_transparent`, `share5` 0.00 on the 15 Nov baseline and
> 3.66 now, at 4 attempts of 5. The previous run left it deliberately unspent because the general form
> of its fix touched every table that follows prose. This run did not guess at that shape. It read the
> engine's own numbers first:
>
> P2W_JAVA_OPTS="-Dp2w.traceLines=/scratch/work/trace.tsv" measure1.py 06_rect_...
>
> 1 flowRow     y=350.00  before=314 line=12   Sub Total
> 1 flowFromBox y=356.00  before=109 line=10   Amount in words: Rupees One Thousand Three H
> 1 flowRow     y=363.00  before=129 line=12   Discount 5%
> 1 flowFromBox y=370.00  before=129 line=11   Pharmacist: K. Ramesh, D.Pharm  •  Reg. No.
> 1 flowRow     y=376.00  before=108 line=12   CGST 6%
> 1 flowFromBox y=384.00  before=149 line=10   Store timing: 8:00 AM to 10:00 PM, all days
> 1 flowRow     y=389.00  before=89  line=12   SGST 6%
> 1 flowFromBox y=398.00  before=169 line=10   Prescription No. 4471 dt. 02-09-2025 — Dr. S
> 1 flowRow     y=415.00  before=328 line=13   NET AMOUNT
> 1 flowFromBox y=430.00  before=290 line=10   Goods once sold are not returnable. Keep med
>
> That is the diagnosis, and it is not the one the previous finding guessed. The page's two columns are
> laid as **one flow**, so each line's pitch is the gap to the line *beside* it — 5.95 to 8.95 pt under
> 7.5 to 8.5 pt type. Every one is under one line box, so `DocxWriter.spacing()` floors it and emits
> `w:lineRule="auto"` with `w:before="0"`:
>
> <w:spacing … w:before="0" w:after="0" w:line="119" w:lineRule="auto"/>   Amount in words …
>
> Under `auto` a reader advances `line/240 × its own line height`, not the pitch in twips. The pitch is
> therefore scaled, once per floored paragraph, and ten of them is the 9 pt compression the pixel
> measurement reads. Word-level positions, source against render: −1.2, −3.3, −4.8, −5.3, −8.2, −8.3,
> −9.2, −9.4, −8.7 pt. Cumulative and uniform, which is what a per-line scaling looks like.
>
> So the attempt was a change, not a reading: solve `lineOut` so the advance equals the pitch the page
> drew. Built, and the row closed —
>
> 06_rect_paid_stamp_red_transparent   share5 0.00  share10 0.00  median 0.96  max 2.40  clean/none
>
> — and then the full corpus was measured on **both** arms, all 244 documents, one JVM per document:
>
> BETTER 51    SAME 178    WORSE 14
>
> Best movers: `66_two_col_footnotes_bottom` 78.06 → 2.92, `312_affidavit_stamp_paper` 64.13 → 1.99,
> `gst-invoice-horizontal-rules-only` 46.21 → 0.38, `eq-inline-01` 38.86 → 6.16,
> `53_single_space_body_15_headings` 13.10 → 0.00, `322_mutual_fund_factsheet` 7.04 → 0.00.
>
> And the 14 that block it: `46_chart_coloured_labels_body_text` 7.30 → **57.66**, `350_question_paper`
> 58.96 → 66.46, `55_sidebar_box_beside_body` 27.54 → 34.13, `70_magazine_drop_cap_photo_caption`
> 32.69 → 37.00, `journal-2col-with-footnotes` 45.94 → 48.13, `382_architecture_diagram` 9.88 → 11.82,
> `374_org_chart` 5.47 → 7.37, `332_bom_on_drawing` 10.67 → 12.08,
> `report-2col-table-spanning-both-columns` 42.37 → 43.39, `Prakashan_Print_Fidelity_Handbook` 68.08 →
> 68.87, `price-list-2col-dense-right-aligned` 2.66 → 3.32, `353_admit_card` 1.22 → 1.82, `eq-mixed-06`
> 70.67 → 70.86, `price-list-right-aligned-amounts` 2.08 → 2.18. None of the 14 changes page count on
> either renderer, so this is not a Stage A trade — it is a Stage B regression.
>
> Two narrowings were built and measured rather than reasoned about. Gate on the pitch being at least
> half a type size: `46_chart` 57.66 → 29.80. Add `beforeTw > 0` on top: `46_chart` 29.80, unchanged.
> Neither contains it, and diffing `word/document.xml` between the arms says why: non-floored paragraphs
> move too (`w:before` 86 → 91, 442 → 454, 2018 → 2059) because `resync()` re-syncs to what was written,
> so **one solved line moves the `before` of every line after it on the page**. A predicate on the
> floored line cannot contain a cascade that starts there.
>
> Under the 19 Dec hard rule there is no trade to accept, so the engine change was reverted in this run:
> `git checkout` the file, rebuild to `8c70c77ab0a19600`, `06_rect` measures 3.66 again,
> `regress.py --check` **PASS**. The row is recorded at attempt 5 of 5 and SKIPPED — closed by evidence,
> which is one of the two ways a row may close.
>
> **What this run did move is the answer to the question the previous run could not answer.** It is not
> "shrink the over-charged `w:before` chain" and it is not a ratio fitted to five points. It is that the
> floored auto line scales the pitch, and the repository already owns the gate that separates the pages
> this arm may move from the pages it may not: `DocxWriter.loFaceEm()` returns `-1` for an unmeasured
> face, and this file's own comment records that gate being measured to remove `350_question_paper` —
> the second-worst row in the regression list above. The next attempt solves
> `lineOut = round(12 × pitchTw / (em × size))`, gated on `loFaceEm(face) >= 0` with `Arial` mapped to
> Liberation Sans's 1.1509, and corrects `spacingTw` so the solved line is not charged as extra page
> height. Both arms, full corpus, 0 worse, or it does not land.
>
> The honest sentence is: 51 documents better, 14 worse, nothing landed. That is a finding, and it is
> in `FINDINGS/20DEC-FLOORSOLVE-THE-FLOORED-AUTO-LINE-SCALES-THE-PITCH-20DEC-fixer.md`.
>
>
>
> Accounts share 22% of their significant words - a different account (the cut is 50%).

## The txt

| | |
|:--|:--|
| Measured | **2026-12-21 01:28** |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **233** (95.5%) |
| Failing at least one check | **11** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 6 documents |

## Subagents

| Agent | Sent to find | Deployed | Landed | Took |
|:--|:--|--:|--:|--:|
| `658XTC26HR8RPVS94QAWB8E2ZQ` |  | - | - | not recorded |
| `0ZKNKNXS7R9PASRMXZS4CK9NP8` |  | - | - | not recorded |

## Timing

| | |
|:--|:--|
| Slot window | 01:01 → running · 1h 17m |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 39 |
| Longest silence | **49.1 min** — from 01:27:57, after `heartbeat from a run that does not hold fixer: gverify: measuring 1 re` |
| Silences over 2 min | 6 |
| Time with no tool call | **66 min of 76 = 87%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **6 min** | `##` |
| build - compiling the engine | **13 min** | `####` |
| measure or build - a conversion, screen or compile writes no beacon | **53 min** | `###############` |
| other - not attributed to a tool | **2 min** | `#` |

The unattributed row is 2 distinct beat(s) that matched no phase. They said:

- `attempt 4 on row 1: autoPage conjunct removed, 18 docs moved, 4 better 2 worse - narrowing the clamp`
- `heartbeat from a run that does not hold fixer: gverify: measuring 1 remaining doc (table-across-page-break-rep`
## Best results this round

| Document | Before | After | Change | Google, every applicable check |
|:--|--:|--:|--:|:--|
| `415_inline_images` | 89.04 | 0.00 | -89.04 | 41/42, failing 18_displacement |
| `checkbox-acroform-08` | 59.75 | 0.32 | -59.43 | 40/42, failing 18_displacement, 51_field_values |
| `601_fillable_admission_form` | 52.39 | 0.00 | -52.39 | 39/42, failing 18_displacement, 23_line_pitch |
| `one-page-rotated-180-degrees` | 81.64 | 43.32 | -38.32 | 42/47, failing 18_displacement, 43_within_10pt_x |
| `411_nested_xobject_transforms` | 31.05 | 0.00 | -31.05 | 39/42, failing 04_chars_missing, 17_matched_runs |

## Next run

**Live stage now: B - the pending list.** Google refused 0, LibreOffice refused 0 of 244, pending 184. Read from the store by this report, not from HANDOFF.

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 184 item(s) you can close - run pending.py and take them in its order before the class below. Row 1 regression:payslip-label-left-amount-right is at 3 of 5 attempts. DO NOT build a charge: this run measured that the band needs 1640 twips (82 pt) and the engine charges 3153 (157.65 pt), and 82 pt is the model's own flow error, not the renderer's growth. Build the SOURCE ANCHOR instead - before' = sourceY - flowY for the page's last flow paragraph, refusing rather than clamping when that would exceed the sheet. The single probe that decides it is in section 6b of FINDINGS/20DEC-ROW1-PAYSLIP-THE-FOOT-BAND-IS-82PT-HIGH-AND-THE-PAGE-HAS-ROOM-20DEC-relay.md: put the anchor's computed gap in the tree's docx and render it in BOTH renderers, recording each residual beside each renderer's (rendered table bottom - flow y). If they differ by the same ~23 pt the two table bottoms do, no charge function can ever close it and the arm must be reported as a renderer split, not fitted away. Also: -Dp2w.autoEm=1.10 is now CLOSED on the Google leg (38/42, med_dy 6.5 -> 7.1) - do not spend the 185-document page-count pass on it. pending.py now deepens a shallow clone itself; the queue is 194, not 243.

> **1 item(s) parked** — each carries what was tried and what would re-open it; see the top of `HANDOFF.md`.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*

  written to tools/p2w-bench/REPORT.md - commit it, so the report survives the run

---

# The run, in full

## Stage

**STAGE B — PENDING ZERO.** Both refusal counts are 0, so Stage A is closed and the pending list is
the work.

| | Google (primary) | LibreOffice (secondary) |
|---|---|---|
| refused (page count) | **0 of 244** | **0 of 244** |
| pass every check offered | **21 of 244** | **70 of 244** |

`gverify.py --report`: `244 verified | 21 pass every check offered | 223 fail at least one | 0 refused`.
`gverify.py --matrix`: `LibreOffice : 70 of 244`, `Google Docs : 21 of 244`. `pending.py`: **185**.
Both clean counts are quoted because either alone is a false picture: LibreOffice calls 70 clean
where Google calls 21.

## Patches: what landed, what did not

| patch | outcome |
|---|---|
| **`measure1.py` runs the pipeline's three DOCX post-passes** | **LANDED** (`9832ddb67`), verified |
| remove `ctx.autoPage` from the Google-box arm (`DocxWriter.java:10417`) | built, measured, **dropped** — does not reach the row, and no measured LibreOffice gain |
| narrow that arm to the exact shift | built, measured, **dropped** — LibreOffice equal to HEAD everywhere |
| raise the attempt-reason cap 200 -> 4000 chars (`skip.py`, `attempt.py`) | **LANDED** |
| the N-line box form (`N x GOOGLE_LINE_EM`) | **geometrically blocked** — see below |

The engine is at HEAD; `regress.py --check` prints PASS on the full corpus, both legs.

## The landed fix: `measure1.py` was measuring a document the engine never emits

`corpus-convert.py` runs three post-passes immediately after `ConvertAll`
(`_merge_carriers`, `_merge_baselines`, `_page_fit`, at `:485-487` and `:989-991`), and `_page_fit`'s
own comment at `:518` says **"CALLED FROM EVERY CONVERSION PATH"**. `measure1.py` is a conversion
path and called none of them — and `measure1.py` is what this pipeline bisects the engine with.

Measured on `322_mutual_fund_factsheet`, one engine:

| step | `word/document.xml` | share5 |
|---|---|---|
| raw `ConvertAll` output | `65580dffb2d741e2` | **0.00** |
| `+ _merge_carriers` (6) | `48c802cb3e627779` | - |
| `+ _merge_baselines` (1) | `9cff75fae04cc348` | **7.04** |
| the pipeline's cache | `9cff75fae04cc348` | **7.04** |

Two post-passes turn this tool's document into the pipeline's byte for byte and 0.00 into 7.04.
**42 of the 228** documents with a cached pipeline `.docx` (18.4%) differ without them; 186 are
byte-identical. Ruled out by measurement: non-determinism (two runs, same hash), shard-dependence
(one-PDF dir and a 3-PDF shard, same hash), layout flags (both env vars unset). Verified after the
fix: `measure1.py` on `322` now emits `9cff75fae04cc348` and scores **7.04**.

**Every bisect conclusion this repo drew with `measure1.py` on any of those 42 documents was drawn
on the wrong document.**

## Rows closed, attempts

**One row closed: `regression:80_gstin_pan_cin_ifsc_table`, at 5 of 5 attempts.** It is closed by
attempts that prove it cannot be closed by the lever they swept — not by ignoring it.

* **Attempt 4** — the 20 Dec proposal (delete `ctx.autoPage &&`) built and measured:
  `word/document.xml` stays `14f2a3b99c28c8cb` and share5 stays **5.41** both ways. The arm does not
  fire on this document. **Refuted by bytes.**
* **Attempt 5** — every bound of the arm instrumented on an out-of-tree build. Of 75 cells, 35 fail
  exactly one bound: **24 at `rowParts=2`, 1 at `rowParts=3`**; `googleBoxTw <= rowLineTw`,
  `before + gBox > rowHeightTw` and `vspan <= 1` all hold. `rowParts` counts **wrap**, not
  paragraphs (`nCps=0` throughout), so these are one-paragraph cells wrapping to two lines — which
  also corrects the 20 Dec mechanism: Google lays **two line boxes**, not a uniform 11.86 pt/row.
  Dropping `rowParts <= 1` takes the row **5.41 -> 3.00** and moves **27 documents**: 6 better
  (`gstin` -2.41, `03_stamp_vertical_90deg` -2.16, `374_org_chart` -1.39, …) and **4 worse**
  (`marksheet-subject-left-marks-right` +0.38, `360_restaurant_menu` +0.19,
  `gst-invoice-3line-items` +0.02, and `75_merged_header_cell_three_columns` into a **new failing
  class**, `displacement -> mixed`). Under OWNERSHIP §4d no trade is landable, so it is recorded and
  not landed.
* **The next shape is geometrically blocked.** `N x GOOGLE_LINE_EM` at N=2 needs **330 tw**; the row
  is **280 tw** and `rowLineTw` is **225 tw**. The 50 tw gap **is** the growth and cannot be absorbed
  inside the cell. The fix for a two-line cell needs `w:trHeight` to carry the second line box, which
  moves page height — **a page-count decision, not a cell-box decision.** That is why attempts 3, 4
  and 5 could not close this row: the lever is outside the arm they were sweeping.

## The error this run made, and the control that caught it

I first reported that `RANKING.csv` was stale for 4 of 8 documents (322 at 7.04 vs 0.00, 600 at
38.53 vs 8.22). **That was wrong and is retracted.** Scoring the pipeline's own cached `.docx` with
`p2w.measure_doc` gives **7.04, 38.53 and 5.41 — exactly `RANKING.csv`**. The table is correct;
`pending.py` is not handing out clean documents.

The error was comparing the table against the tool I had not yet validated. The control that decides
is the one that removes the suspect tool entirely — score the bytes the pipeline itself holds — and
it takes one command. I ran it last instead of first. The wrong finding is committed with a
retraction banner rather than deleted, so the next run can see that the reasoning was tried.

## Two sub-agent angles

Both deployed and both produced findings that landed:

1. **`measure1` vs the pipeline** — found the three missing post-passes and the 42-of-228 blast
   radius. **This became the landed fix.**
2. **The `gstin` arm bound** — instrumented the arm and named `rowParts <= 1` as the only failing
   bound, with the full trade table. **This closed the row.**

## What remains

* **185 pending rows**; row 1 closed, the next row is untouched.
* **23 of the 42** `measure1`-affected documents still have no score-delta measurement.
* Every bisect conclusion in the repo drawn with `measure1.py` on those 42 documents needs
  re-examining against the fixed tool.
* `regression:80_gstin_pan_cin_ifsc_table` is closed but **not fixed**: its lever is a page-count
  decision that no attempt has taken.

## Duration

Claimed 01:01 IST, released 02:52 IST — **1 h 51 m** by the clock.

`report.py` prints **27 min** for this slot, and that number is wrong for the reason
`FINDINGS/RUN-WINDOW-RESETS-AND-THE-RUN-LOOKS-SHORT-11DEC-agent.md` already records: `round.py`
restamps the start when it inherits a dead record. Both numbers are given rather than the tool's.

## Honest summary

No document became clean in Google; the clean count is 21, where it started, and both refusal counts
were already 0. What this run produced is a **landed fix to the instrument the pipeline bisects
with** — 42 documents' worth of wrong measurements, now correct — one row closed on evidence, a
recorded trade with its full table, and the retraction of a claim this run made and disproved itself.
