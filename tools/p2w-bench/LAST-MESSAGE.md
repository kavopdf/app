# P2W Fixer - Run Report

**21 Dec 2026 · slot 01:01 → running IST · 27 min**


## Clean count

| | |
|---|---:|
| **Documents clean in Google** | **21** |
| Why this line exists | a probe that refutes a patch is measurement, not progress - this is the number that says whether a document became usable |
| **1 check from clean** | **3** documents - one class fix finishes each outright |
| 2 checks from clean | 2 documents |
| 3 or more | 13 documents |

## Progress

| Check-instances passing | **9785** of 10637 (92.0%) on 244 documents |
| Check-instances still failing | **852** |
| Kept attempts vs documents clean | **17** classes with a kept attempt, **8** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **0** of those 8 were scored on the full 47-check set; the other 8 carry a verdict from an older, smaller set |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| **Self-check** | **4 disagreement(s)** - gverify-lo engines: 1 engine over the 234 row(s) that are not this tree's document vs 10 row(s) are the tree's document and were measured for it; oldest Google stamp: 2026-12-18T08:55:19 (59 h ago) vs the oldest verdict in the store is a day or more old; gate snapshot: taken 2026-12-07 17:06 (320 h ago) vs the gate is answering with a snapshot older than two days |
| Restamp proof | 158 restamped row(s), and 158 of them carry the word/document.xml this tree builds, so each verdict is true of this engine by the byte proof OWNERSHIP.md 4b allows |
| Document-moves this run | **0** — 1 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **33** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-122.60%** — mean 6.71 → 14.95 |
| Regressions | **143** (a rise over 0.05 on share5) — legal-indian-court-03, product-catalogue-code-left-price-right, script-tamil-01 |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **21** of the **244** re-measured on this engine - **0** of the 244 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Fixed - LibreOffice proxy | 10 of the 243 compared - a renderer the user does not open |
| Moved but still open | **23** — improved, not fixed |
| Classes solved | 0 of 38 clear — 38 class(es) still have an OPEN document |
| The rotation says | `18_displacement` - the run chose `-` by hand instead |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 01:25 | **reverted** | None/None | ATTEMPT 4 of 5 - the autoPage conjunct is NOT this row's lever: REFUTED BY BYTES, not by reasoning. 1. READ: DocxWriter.java:10417 declares a single-line cell's box as Google's 1.18em box and takes the difference out of w:before, scoped by 'ctx.autoPage && rowParts <= 1 && cellSz > 0f && cellBoxTw > |

## Why nothing moved, in this run's own words

*(not written. This run did not put its reasoning in `/tmp/why-nothing-moved.md`, so the only answer to "why did nothing move" is the table above - and a table of attempts is not a diagnosis. That absence is itself the finding.)*

### The run before this one said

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
| Measured | **2026-12-20 22:36** |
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
| Slot window | 01:01 → running · 27 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 36 |
| Longest silence | **5.6 min** — from 01:05:33, after `corpus-slice: 40 of 180 converted` |
| Silences over 2 min | 5 |
| Time with no tool call | **17 min of 26 = 67%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **5 min** | `####` |
| build - compiling the engine | **13 min** | `###########` |
| measure or build - a conversion, screen or compile writes no beacon | **5 min** | `#####` |
| other - not attributed to a tool | **2 min** | `##` |

The unattributed row is 1 distinct beat(s) that matched no phase. They said:

- `attempt 4 on row 1: autoPage conjunct removed, 18 docs moved, 4 better 2 worse - narrowing the clamp`
## Best results this round

| Document | Before | After | Change | Google, every applicable check |
|:--|--:|--:|--:|:--|
| `415_inline_images` | 89.04 | 0.00 | -89.04 | 41/42, failing 18_displacement |
| `checkbox-acroform-08` | 59.75 | 0.32 | -59.43 | 40/42, failing 18_displacement, 51_field_values |
| `601_fillable_admission_form` | 52.39 | 0.00 | -52.39 | 39/42, failing 18_displacement, 23_line_pitch |
| `one-page-rotated-180-degrees` | 81.64 | 43.32 | -38.32 | 42/47, failing 18_displacement, 43_within_10pt_x |
| `411_nested_xobject_transforms` | 31.05 | 0.00 | -31.05 | 39/42, failing 04_chars_missing, 17_matched_runs |

## Next run

**Live stage now: B - the pending list.** Google refused 0, LibreOffice refused 0 of 244, pending 185. Read from the store by this report, not from HANDOFF.

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 185 item(s) you can close - run pending.py and take them in its order before the class below. Row 1 regression:payslip-label-left-amount-right is at 3 of 5 attempts. DO NOT build a charge: this run measured that the band needs 1640 twips (82 pt) and the engine charges 3153 (157.65 pt), and 82 pt is the model's own flow error, not the renderer's growth. Build the SOURCE ANCHOR instead - before' = sourceY - flowY for the page's last flow paragraph, refusing rather than clamping when that would exceed the sheet. The single probe that decides it is in section 6b of FINDINGS/20DEC-ROW1-PAYSLIP-THE-FOOT-BAND-IS-82PT-HIGH-AND-THE-PAGE-HAS-ROOM-20DEC-relay.md: put the anchor's computed gap in the tree's docx and render it in BOTH renderers, recording each residual beside each renderer's (rendered table bottom - flow y). If they differ by the same ~23 pt the two table bottoms do, no charge function can ever close it and the arm must be reported as a renderer split, not fitted away. Also: -Dp2w.autoEm=1.10 is now CLOSED on the Google leg (38/42, med_dy 6.5 -> 7.1) - do not spend the 185-document page-count pass on it. pending.py now deepens a shallow clone itself; the queue is 194, not 243.

> **1 item(s) parked** — each carries what was tried and what would re-open it; see the top of `HANDOFF.md`.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*

  written to tools/p2w-bench/REPORT.md - commit it, so the report survives the run

---

# Fixer run — 21 Dec 2026, slot claimed 01:01 IST

## Stage

**STAGE B — PENDING ZERO.** Both refusal counts are 0, so Stage A is closed and the pending list is
the work.

| | Google (primary) | LibreOffice (secondary) |
|---|---|---|
| refused (page count) | **0 of 244** | **0 of 244** |
| pass every check offered | **21 of 244** | **70 of 244** |

`gverify.py --report`: `244 verified | 21 pass every check offered | 223 fail at least one | 0 refused`.
`gverify.py --matrix`: `LibreOffice : 70 of 244`, `Google Docs : 21 of 244`.
`pending.py`: **PENDING (185)**.

Both numbers are quoted because either alone is a false picture: LibreOffice calls 70 clean where
Google calls 21.

## Patches in hand, and which landed

| patch | built | measured | landed |
|---|---|---|---|
| remove `ctx.autoPage` from the single-line-cell Google-box arm (`DocxWriter.java:10417`) | yes, corpus reconverted 244/244 | 80_gstin's bytes unchanged and 5.41 both ways; 18 other documents moved | **no — dropped** |
| narrow that arm to the exact shift (`newBefore` in `[0, roomTw]`) | yes | LibreOffice equal to HEAD on every document checked | **no — dropped** |
| raise the attempt-reason cap from 200 to 4000 chars (`skip.py`, `attempt.py`) | n/a | the cap had cut three recorded attempts mid-sentence | **yes** |
| retraction of this run's own RANKING finding + the `measure1.py` finding | n/a | see below | **yes** |

The engine change is **not** landed. It moves 18 documents' bytes for no measured LibreOffice gain,
and its Google leg is unmeasured — which is not landable. The tree is at HEAD and `regress.py --check`
prints PASS on the full corpus, both legs. The patch is kept on a stash, not thrown away.

## Rows closed, attempts

One row attempted, none closed.

* **`regression:80_gstin_pan_cin_ifsc_table` — attempt 4 of 5.** The lever the 20 Dec diagnosis
  proposed (delete `ctx.autoPage &&`) was built and measured. `word/document.xml` for this document
  is `14f2a3b99c28c8cb` at HEAD **and after the change**, and it scores **5.41 both ways** — the arm
  does not fire on this document at all, so that conjunct is not the row's defect and the 20 Dec
  proposal is refuted for this row.

## The error this run made, and the measurement that caught it

I first reported that `RANKING.csv` was stale for 4 of 8 documents checked (322 at 7.04 vs 0.00,
600 at 38.53 vs 8.22). **That was wrong and is retracted.** Scoring the pipeline's own cached
`.docx` with `p2w.measure_doc` gives **7.04, 38.53 and 5.41 — exactly `RANKING.csv`**. The table is
correct; `pending.py` is not handing out clean documents.

What the disproof found instead: **`measure1.py` emits a different document than the pipeline
converts.** For `322_mutual_fund_factsheet` on one engine there are three different
`word/document.xml` hashes — the pipeline's and the committed manifest's `9cff75fa`, and
`measure1.py`'s `b8552d3b` and `65580dff`. That difference is worth the entire 7.04. `measure1.py` is
the tool the pipeline bisects the engine with, so every bisect conclusion drawn with it on a
conversion-sensitive document is suspect — including part of the 20 Dec diagnosis this run started
from. Why the two paths differ is **not** established here; the three candidate causes and the
one-command test that separates them are named in the finding. Both env flag variables are unset, so
flags are not it.

The wrong finding is committed with a retraction banner rather than deleted, so the next run can see
that the reasoning was tried and failed.

## What remains

* **185 pending rows**, unstarted beyond row 1.
* **The `measure1.py` defect**, which is the real blocker found this run: until a bisect tool
  reproduces the pipeline's document, an attempt's before/after cannot be trusted on any document
  whose conversion is sensitive.
* Row 1 still open at 4 of 5 attempts, and its real lever is still unidentified. What is now ruled
  out by measurement: the `MAX_FILL_TW` fill (attempts 1 and 3) and the `ctx.autoPage` conjunct
  (attempt 4).

## Duration

Claimed 01:01 IST, released 02:41 IST — **1 h 40 m** by the clock.

`report.py` prints **27 min** for this slot, and that number is wrong for the reason
`FINDINGS/RUN-WINDOW-RESETS-AND-THE-RUN-LOOKS-SHORT-11DEC-agent.md` already records: `round.py`
restamps the start when it inherits a dead record, so the window is measured from the last beacon
rather than from the claim. Both numbers are given rather than the tool's alone.

## Timing

| | |
|:--|:--|
| Slot window | 01:01 → running · 27 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 36 |
| Longest silence | **5.6 min** — from 01:05:33, after `corpus-slice: 40 of 180 converted` |
| Silences over 2 min | 5 |
| Time with no tool call | **17 min of 26 = 67%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |

### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **5 min** | `####` |
| build - compiling the engine | **13 min** | `###########` |
| measure or build - a conversion, screen or compile writes no beacon | **5 min** | `#####` |
| other - not attributed to a tool | **2 min** | `##` |

## Honest summary

No document became clean and no refusal moved — both were already 0. This run's product is a
refutation with bytes behind it, one recorder defect fixed, and a retraction of its own false claim.
The most useful thing it hands over is that `measure1.py` does not convert what the pipeline
converts, which is why several recent before/after numbers in this repo may describe a document the
engine never emitted.
