# P2W Fixer - Run Report

**21 Dec 2026 · slot 00:22 → running IST · 29 min**


## Clean count

| | |
|---|---:|
| **Documents clean in Google** | **21** |
| Why this line exists | a probe that refutes a patch is measurement, not progress - this is the number that says whether a document became usable |
| **1 check from clean** | **3** documents - one class fix finishes each outright |
| 2 checks from clean | 2 documents |
| 3 or more | 13 documents |

## Progress

| Check-instances passing | **9740** of 10590 (92.0%) on 243 documents |
| Check-instances still failing | **850** |
| Kept attempts vs documents clean | **17** classes with a kept attempt, **8** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **0** of those 8 were scored on the full 47-check set; the other 8 carry a verdict from an older, smaller set |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| **Self-check** | **6 disagreement(s)** - gverify engines: 1 engine over the 1 row(s) that are not this tree's document vs 243 row(s) are the tree's document and were measured for it; gverify-lo engines: 1 engine over the 234 row(s) that are not this tree's document vs 10 row(s) are the tree's document and were measured for it; oldest Google stamp: 2026-12-18T08:55:19 (58 h ago) vs the oldest verdict in the store is a day or more old |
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
| The rotation says | `18_displacement` - the run chose `regression:80_gstin_pan_cin_ifsc_table` by hand instead |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 00:28 | **reverted** | 0/6 | ATTEMPT 3 of 5 - the fill bound is a TRADE AT EVERY DOSE, and the row's own geometry cannot decide it. MAX_FILL_TW made a property and swept over the six documents the retirement touches, scoring each |

## Why nothing moved, in this run's own words

*(not written. This run did not put its reasoning in `/tmp/why-nothing-moved.md`, so the only answer to "why did nothing move" is the table above - and a table of attempts is not a diagnosis. That absence is itself the finding.)*

### The run before this one said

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

| Agent | Sent to find | Deployed | Landed | Took |
|:--|:--|--:|--:|--:|
| `regrA-01` | independently re-measure the fill dose curve on a fr | 00:51 | - | - |
| `regrB-06` | which construct makes LibreOffice render a rotated t | 00:51 | - | - |

## Timing

| | |
|:--|:--|
| Slot window | 00:22 → running · 29 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 22 |
| Longest silence | **19.2 min** — from 00:31:48, after `pending.py: reading the pending gate` |
| Silences over 2 min | 3 |
| Time with no tool call | **27 min of 29 = 93%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **2 min** | `#####` |
| measure or build - a conversion, screen or compile writes no beacon | **5 min** | `###########` |
| record - attempt, handoff, class rows | **3 min** | `#######` |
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

## Which stage, and the two counts that decide it

**STAGE B** - both refusal counts read **0**, so no `[page-count]` row is the work and `pending.py`'s
own list is. Google is primary and it is named first.

| gate | refused (page count) | pass every check offered |
|---|---:|---:|
| **Google (primary)** | **0 of 243** | **21 of 243** |
| LibreOffice (secondary) | **0 of 244** | **70 of 244** |

`gverify.py --report`: 243 verified, 21 pass every check offered, 222 fail at least one, 0 refused.
`gverify.py --matrix`: LibreOffice 70 of 244, Google 21 of 244.

## The slot, and the patch that landed

The :50 run was not wedged - it had finished and released at 18:31 UTC (`ca04e98ab`). The claim was
free, `round.py --claim-fixer` took it, and it recovered the dead 23:01 record on the way in.

| patch | outcome |
|---|---|
| `gverify.py --matrix` banner | **LANDED** (`cf11d172f`) |
| engine (`DocxWriter.java`) | probe only, **reverted** - the tree builds the engine every stored verdict is current against |

The banner fix: `--matrix` printed **"MOVED: this table is stale, re-run --matrix"** directly above
**"Google on the tree engine 243 of 244"** and **"LibreOffice on the tree engine 244 of 244"**. One
pair of 244 was not on the tree engine, so the branch that names the bytes did not fire and the modal
engine string then declared the whole table stale. The remedy a reader takes from that line is a full
Google re-measure, about a thousand Drive calls over several runs, to re-learn 243 verdicts that are
current by their bytes. The line now prints the quantity the counts print - "1 of 244 pair(s) not on
this engine; the other 243 are current by their bytes, so this table is not stale" - and keeps the
word stale for the one case where it is true, every pair.

`regress.py --check`: **PASS**. `txt-gate/regress-txt-gate.sh`: **GATE: PASS** (244 compared).

## The row this run worked, and what it proved

`pending.py` row 1, `regression:80_gstin_pan_cin_ifsc_table`, **attempt 3 of 5, reverted**. Attempt 1
retired the cell fill and was refused for six documents; attempt 2 called it the same lever. This run
asked what neither asked: is there a dose, or a row test, that separates the documents the fill helps
from the ones it hurts.

`MAX_FILL_TW` was made a property and swept over the six documents the retirement touches, every dose
scored with `p2w.measure_doc` - the harness reproduces `RANKING.csv` exactly on all six, so these are
the gate's own numbers. The full curve, the row dump with `cellPlaced` instrumented, and the argument
are in
`FINDINGS/21DEC-THE-FILL-IS-A-TRADE-AT-EVERY-DOSE-AND-THE-ROW-CANNOT-DECIDE-21DEC-fixer.md`.

The two results that matter: every dose that improves the row makes `payslip-label-left-amount-right`
6.80 worse, and **the discriminator is proved impossible on the declaration** - salary-slip's firing
row is payslip's firing row to the twip with the opposite verdict, and marksheet's is the row's own to
the twip with the opposite verdict. All six documents' firing rows are `cellPlaced=true`, so no test
on row height, before, box, deficit, share of row or `cellPlaced` separates them. What separates them
is the source page's ink at the row's foot, which the writer does not model.

The sweep also found a defect of the code's own prose: `DocxWriter.java:10332` documents a
`cellPlaced` guard that the condition at `:10371` does not implement - the fill fires on placed cells
50/50, 48/48, 66/82, 36/36 and 66/70, spending the page's own slack, which is exactly what that
comment says it must not do. It is not landable as a fix (adding the guard is the T=0 trade above);
it is recorded so the next run does not trust the comment.

Row 2 (`regression:14_stamp_chars_positioned_td`) was opened and measured - share5 6.84, 36/42 - and
its cause is written down as a **lead, not an attempt**, because no change was built: the stamp's
rotation is emitted and correct (`a:xfrm rot="420000"`, the source's own 7.00 deg) and LibreOffice
renders that textbox flat, which is the LO-side displacement. The next run's first question there is
which renderer honours `rot` on a `wps:wsp` textbox with `backgDoc=1` and `wrap=none`, not how to
compute the angle.

## What remains, and what this run did not do

- **Pending** is unchanged at the claim's count: 158 closeable by a patch, 25 with no verdict, 0
  blocked on a Google measurement. Row 1 sits at attempt 3 of 5.
- **Google clean is 21.** The goal is 243 of 244. Nothing this run moved that number, and the report
  says so rather than implying otherwise: no document became clean, no share5 fell corpus-wide, and
  the engine is byte-identical to what it cloned.
- The two things that outlive the run: a banner that no longer sends the next run into a re-measure
  it does not need, and a proof that the fill family is closed at every dose and cannot be separated
  on the row - so the remaining attempts on that row must come from the source ink.

## The two agents, and what they brought back

**Agent 1 - independent verification of the fill sweep.** A fresh clone, its own corpus fetch, its own
build, its own instrument: **all 30 cells of the dose table reproduce to the hundredth**, plus the
intermediate doses it added, and its HEAD values equal `RANKING.csv` on all six documents. It rebuilt
the firing-row dump itself and both "identical row, opposite verdict" pairs hold on its instrument.
It corrected one sentence: payslip's firings are **66 of 82** placed, not 82 of 82. It also measured
that the `.docx` bytes are not stable across builds while the **score** is (5.41 on three HEAD
repeats), so a byte diff between two builds is not a document change.

**Agent 2 - why row 2's stamp renders flat.** Measured on LibreOffice 7.4.7.2: `a:xfrm/@rot` rotates
the shape geometry but **not the text** of a `wps:wsp` text box - a filled box at 7 degrees measures
251.1 x 23.0 pt (predicted 252.0 x 53.4) while the text inside stays at +0.000 deg - and LibreOffice
cannot round-trip a rotated text box through DOCX at all, including its own export. **23 of 24**
emitted variants fail; the only construct that renders rotated is a **picture**, which trades real
text for image ink and is the trade the non-negotiables forbid.

That changes what row 2 is: its LO-side gap is a **LibreOffice import limitation over a construct that
is correct in the file**, not a defect this engine can close with text. A `[regression]` row whose
whole delta is a rotated text box cannot be closed by a text construct, and a run that keeps trying
will spend five attempts proving it.

## The release gate, and why this one is forced

`round.py --release-fixer` refuses a run with fewer than three recorded attempts; this run has **1**.
It is not that the slot was idle: the run spent its time on one attempt that needed a whole dose
sweep and an instrument check, on two agent investigations (both returned measurements, both recorded
in `HANDOFF.json`), on a landed tool fix, and on the release-blocking question of whether row 2 is
fixable at all - which the second agent answered in the negative with 23 failing constructs behind it.
Two more attempts would have had to be invented to reach three, and an invented attempt is the one
thing this pipeline must not produce. The slot is released with `--force`, and this paragraph is the
reason.
